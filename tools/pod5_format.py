"""
POD5 Archive & .SUBB Subtitle Binary Library for Ghostbusters: The Video Game (2009)
Supports bit-exact reading, round-trip verification, and fast streaming repacks.
"""

from __future__ import annotations
import struct
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


# Precompute 256-entry lookup table for CRC-32/MPEG-2
# (poly=0x04C11DB7, init=0xFFFFFFFF, ref_in=False, ref_out=False, xor_out=0x00000000)
def _make_crc32_mpeg2_table() -> Tuple[int, ...]:
    table = []
    for i in range(256):
        crc = i << 24
        for _ in range(8):
            if crc & 0x80000000:
                crc = ((crc << 1) ^ 0x04C11DB7) & 0xFFFFFFFF
            else:
                crc = (crc << 1) & 0xFFFFFFFF
        table.append(crc)
    return tuple(table)


_CRC_TABLE = _make_crc32_mpeg2_table()


def crc32_mpeg2(data: bytes | bytearray | memoryview, init: int = 0xFFFFFFFF) -> int:
    table = _CRC_TABLE
    crc = init & 0xFFFFFFFF
    for b in data:
        crc = ((crc << 8) & 0xFFFFFFFF) ^ table[((crc >> 24) ^ b) & 0xFF]
    return crc


@dataclass
class Pod5Entry:
    index: int
    name: str
    name_offset: int
    size: int
    offset: int
    uncomp_size: int
    flags: int
    timestamp: int
    crc: int


class Pod5Archive:
    """Reader and streaming patcher/repacker for Terminal Reality POD5 archives."""

    HEADER_SIZE = 0x180
    HEADER_CRC_END = 0x170  # 368 bytes total; CRC covers [8:368]

    def __init__(self, path: str):
        self.path = path
        self.header_raw = b""
        self.entries: List[Pod5Entry] = []
        self.entry_by_name: Dict[str, Pod5Entry] = {}
        self.str_table = b""
        self.audit_bytes = b""
        self.dep_bytes = b""
        self._load_metadata()

    def _load_metadata(self) -> None:
        with open(self.path, "rb") as f:
            self.header_raw = f.read(self.HEADER_SIZE)
            magic = self.header_raw[:4]
            if magic != b"POD5":
                raise ValueError(f"{self.path}: expected POD5 magic, got {magic!r}")

            file_count, audit_count, _rev, _prio = struct.unpack_from("<IIII", self.header_raw, 0x58)
            dir_offset, _dir_crc, str_size, dep_count, _dep_crc, _audit_crc = struct.unpack_from(
                "<IIIIII", self.header_raw, 0x108
            )

            f.seek(dir_offset)
            dir_bytes = f.read(file_count * 28)
            self.str_table = f.read(str_size)
            if dep_count > 0:
                # Dependencies sit before or after? Verify if needed; GB2009 PODs have dep_count=0
                self.dep_bytes = f.read(dep_count * 264)
            self.audit_bytes = f.read(audit_count * 312) if audit_count > 0 else b""

            self.entries.clear()
            self.entry_by_name.clear()
            for i in range(file_count):
                name_off, size, offset, uncomp_size, flags, timestamp, crc = struct.unpack_from(
                    "<7I", dir_bytes, i * 28
                )
                end = self.str_table.find(b"\x00", name_off)
                name = self.str_table[name_off:end].decode("ascii")
                entry = Pod5Entry(
                    index=i,
                    name=name,
                    name_offset=name_off,
                    size=size,
                    offset=offset,
                    uncomp_size=uncomp_size,
                    flags=flags,
                    timestamp=timestamp,
                    crc=crc,
                )
                self.entries.append(entry)
                self.entry_by_name[name.lower()] = entry

    def read_entry(self, name_or_entry: str | Pod5Entry) -> bytes:
        entry = (
            self.entry_by_name[name_or_entry.lower()]
            if isinstance(name_or_entry, str)
            else name_or_entry
        )
        with open(self.path, "rb") as f:
            f.seek(entry.offset)
            return f.read(entry.size)

    def rebuild_patched(self, out_path: str, replacements: Dict[str, bytes]) -> int:
        """
        Stream-rebuilds the POD5 archive to `out_path`, replacing any file whose
        lowercase internal path is in `replacements` while copying untouched files
        directly from the source archive without re-hashing them.
        Returns the number of replaced entries.
        """
        norm_rep = {k.replace("/", "\\").lower(): v for k, v in replacements.items()}
        replaced_count = 0

        new_dir = bytearray(len(self.entries) * 28)
        header = bytearray(self.header_raw)

        with open(self.path, "rb") as src, open(out_path, "wb") as dst:
            # Write placeholder header (will overwrite at end once offsets/CRCs are known)
            dst.write(header)
            pos = self.HEADER_SIZE

            for i, entry in enumerate(self.entries):
                # Align start of each file entry to 32-byte (0x20) boundary
                aligned_pos = (pos + 0x1F) & ~0x1F
                if aligned_pos > pos:
                    dst.write(b"\x00" * (aligned_pos - pos))
                    pos = aligned_pos

                key = entry.name.lower()
                if key in norm_rep:
                    new_data = norm_rep[key]
                    dst.write(new_data)
                    new_size = len(new_data)
                    new_uncomp = new_size if entry.uncomp_size == entry.size else entry.uncomp_size
                    new_crc = crc32_mpeg2(new_data)
                    replaced_count += 1
                else:
                    # Copy raw bytes directly from original POD5 in 4 MB chunks
                    src.seek(entry.offset)
                    rem = entry.size
                    while rem > 0:
                        chunk = src.read(min(rem, 4 * 1024 * 1024))
                        if not chunk:
                            raise IOError(f"Unexpected EOF copying {entry.name}")
                        dst.write(chunk)
                        rem -= len(chunk)
                    new_size = entry.size
                    new_uncomp = entry.uncomp_size
                    new_crc = entry.crc

                struct.pack_into(
                    "<7I",
                    new_dir,
                    i * 28,
                    entry.name_offset,
                    new_size,
                    pos,
                    new_uncomp,
                    entry.flags,
                    entry.timestamp,
                    new_crc,
                )
                pos += new_size

            # Directory starts immediately after the last file's final byte (no alignment)
            dir_offset = pos
            dst.write(new_dir)
            dst.write(self.str_table)
            if self.dep_bytes:
                dst.write(self.dep_bytes)
            if self.audit_bytes:
                dst.write(self.audit_bytes)

            # Recompute directory CRC (covers directory entries + string table)
            dir_crc = crc32_mpeg2(self.str_table, crc32_mpeg2(new_dir))
            struct.pack_into("<II", header, 0x108, dir_offset, dir_crc)

            if self.audit_bytes:
                audit_crc = crc32_mpeg2(self.audit_bytes)
                struct.pack_into("<I", header, 0x11C, audit_crc)

            # Recompute header CRC (covers header[8:368])
            hdr_crc = crc32_mpeg2(memoryview(header)[8 : self.HEADER_CRC_END])
            struct.pack_into("<I", header, 0x004, hdr_crc)

            dst.seek(0)
            dst.write(header)

        return replaced_count


# ---------------------------------------------------------------------------
# .SUBB v3 Subtitle Binary Parser & Builder (FMV Cutscenes in COMMON.POD)
# ---------------------------------------------------------------------------

LANG_SLOTS = [
    "en",      # 0: English (Primary target for mod)
    "fr",      # 1: French
    "it",      # 2: Italian
    "es",      # 3: Spanish
    "de",      # 4: German
    "en_alt1", # 5: English fallback
    "en_alt2", # 6: English fallback
    "nl",      # 7: Dutch
    "en_alt3", # 8: English fallback
    "en_alt4", # 9: English fallback
    "en_alt5", # 10: English fallback
    "en_alt6", # 11: English fallback
    "en_alt7", # 12: English fallback
]

ENGLISH_FALLBACK_INDICES = (0, 5, 6, 8, 9, 10, 11, 12)


def parse_subb(data: bytes) -> dict:
    """Parses a v3 .subb binary subtitle file into a lossless dict."""
    if len(data) < 0x1C:
        raise ValueError(f".subb too short ({len(data)} bytes)")
    version, = struct.unpack_from("<I", data, 0)
    if version != 3:
        raise ValueError(f"Unsupported .subb version {version} (expected 3)")
    guid_hex = data[4:20].hex()
    flags, count = struct.unpack_from("<II", data, 0x14)

    pos = 0x1C
    entries = []
    for idx in range(count):
        langs = []
        for _ in range(13):
            end = data.find(b"\x00", pos)
            if end == -1:
                raise ValueError("Unterminated string in .subb")
            s = data[pos:end].decode("utf-8")
            langs.append(s)
            pos += (end - pos + 4) & ~3
        start_sec, end_sec = struct.unpack_from("<ff", data, pos)
        pos += 8
        entries.append(
            {
                "index": idx,
                "start_sec": round(float(start_sec), 4),
                "end_sec": round(float(end_sec), 4),
                "start_hex": data[pos - 8 : pos - 4].hex(),
                "end_hex": data[pos - 4 : pos].hex(),
                "en": langs[0],
                "id": "",
                "_orig_langs": langs,
            }
        )

    if pos != len(data):
        raise ValueError(f"Trailing bytes in .subb: parsed {pos} of {len(data)}")

    return {
        "version": version,
        "guid_hex": guid_hex,
        "flags": flags,
        "count": count,
        "entries": entries,
    }


def build_subb(doc: dict) -> bytes:
    """Compiles a parsed .subb dict back into binary v3 format."""
    out = bytearray()
    out.extend(struct.pack("<I", doc["version"]))
    out.extend(bytes.fromhex(doc["guid_hex"]))
    out.extend(struct.pack("<II", doc["flags"], len(doc["entries"])))

    for item in doc["entries"]:
        langs = list(item["_orig_langs"])
        id_text = (item.get("id") or "").strip()
        if id_text:
            for slot in ENGLISH_FALLBACK_INDICES:
                langs[slot] = id_text

        for s in langs:
            raw = s.encode("utf-8") + b"\x00"
            pad_len = ((len(raw) + 3) & ~3) - len(raw)
            out.extend(raw)
            if pad_len:
                out.extend(b"\x00" * pad_len)

        if "start_hex" in item and "end_hex" in item:
            out.extend(bytes.fromhex(item["start_hex"]))
            out.extend(bytes.fromhex(item["end_hex"]))
        else:
            out.extend(struct.pack("<ff", float(item["start_sec"]), float(item["end_sec"])))

    return bytes(out)
