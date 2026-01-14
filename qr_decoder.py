#!/usr/bin/env python3
"""
QR Code Reverse Engineering Tool
Decode, analyze, and extract data from QR codes
"""

import re
import hashlib
import zlib
import json
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class DecodedQRCode:
    """Decoded QR code data"""
    raw_input: str
    type_code: Optional[str] = None
    year: Optional[int] = None
    month: Optional[int] = None
    day: Optional[int] = None
    sequence_or_hour: Optional[int] = None
    identifier: Optional[str] = None
    checksum: Optional[str] = None
    format_detected: str = "Unknown"
    date_extracted: Optional[str] = None
    validation_status: str = "Not validated"

class QRCodeDecoder:
    """Advanced QR Code decoder with pattern matching and validation"""
    
    def __init__(self, qr_hex: str):
        self.raw = qr_hex.upper().strip()
        self.decoded = DecodedQRCode(raw_input=self.raw)
        self.validation_results = {}
    
    def decode(self) -> DecodedQRCode:
        """Main decoding method - tries multiple patterns"""
        
        # Try different decoding patterns
        patterns = [
            self._pattern_type_datetime_id_checksum,  # A2-YYYY-MM-DD-HH-ID-CHECKSUM
            self._pattern_type_date_seq_id_checksum,  # A2-YYYY-MM-DD-SEQ-ID-CHECKSUM
            self._pattern_sequential_fields,           # Sequential field breakdown
        ]
        
        for pattern_func in patterns:
            result = pattern_func()
            if result:
                self.decoded = result
                return self.decoded
        
        # If no pattern matches, do basic parsing
        self.decoded = self._fallback_parsing()
        return self.decoded
    
    def _pattern_type_datetime_id_checksum(self) -> Optional[DecodedQRCode]:
        """
        Pattern: A2-2025-04-21-39-CA0A0F-9B1AC68F
        Type(2) + Year(4) + Month(2) + Day(2) + HourSeq(2) + ID(6) + Checksum(8)
        """
        
        pattern = r'^([A-Z])(\d)(\d{4})(\d{2})(\d{2})(\d{2})([0-9A-F]{6})([0-9A-F]{8})$'
        match = re.match(pattern, self.raw)
        
        if match and len(self.raw) == 26:
            decoded = DecodedQRCode(
                raw_input=self.raw,
                type_code=match.group(1) + match.group(2),
                year=int(match.group(3)),
                month=int(match.group(4)),
                day=int(match.group(5)),
                sequence_or_hour=int(match.group(6)),
                identifier=match.group(7),
                checksum=match.group(8),
                format_detected="Type(2) + DateTime(8) + TimeSeq(2) + ID(6) + Checksum(8)"
            )
            
            # Extract date
            decoded.date_extracted = f"{decoded.year}-{decoded.month:02d}-{decoded.day:02d}"
            
            return decoded
        
        return None
    
    def _pattern_type_date_seq_id_checksum(self) -> Optional[DecodedQRCode]:
        """Alternative pattern with different field widths"""
        
        if len(self.raw) != 26:
            return None
        
        try:
            decoded = DecodedQRCode(
                raw_input=self.raw,
                type_code=self.raw[0:2],
                year=int(self.raw[2:6]),
                month=int(self.raw[6:8]),
                day=int(self.raw[8:10]),
                sequence_or_hour=int(self.raw[10:12]),
                identifier=self.raw[12:18],
                checksum=self.raw[18:26],
                format_detected="Sequential parse: Type + Date + Hour/Seq + ID + Checksum"
            )
            
            decoded.date_extracted = f"{decoded.year}-{decoded.month:02d}-{decoded.day:02d}"
            
            return decoded
        except (ValueError, IndexError):
            return None
    
    def _pattern_sequential_fields(self) -> Optional[DecodedQRCode]:
        """Try to identify fields sequentially"""
        
        if len(self.raw) < 10:
            return None
        
        try:
            # Assume: 2 chars type + rest is data
            type_code = self.raw[0:2]
            
            # Check if positions 2-6 are numeric (year)
            if self.raw[2:6].isdigit():
                year = int(self.raw[2:6])
                if 2000 <= year <= 2100:
                    # Check if next 2 are numeric (month)
                    if self.raw[6:8].isdigit():
                        month = int(self.raw[6:8])
                        if 1 <= month <= 12:
                            # Found a valid date pattern
                            if self.raw[8:10].isdigit():
                                day = int(self.raw[8:10])
                                if 1 <= day <= 31:
                                    
                                    decoded = DecodedQRCode(
                                        raw_input=self.raw,
                                        type_code=type_code,
                                        year=year,
                                        month=month,
                                        day=day,
                                        sequence_or_hour=int(self.raw[10:12]) if len(self.raw) > 12 and self.raw[10:12].isdigit() else None,
                                        identifier=self.raw[12:18] if len(self.raw) >= 18 else None,
                                        checksum=self.raw[18:26] if len(self.raw) >= 26 else None,
                                        format_detected="Date pattern detected in sequential fields"
                                    )
                                    
                                    decoded.date_extracted = f"{year}-{month:02d}-{day:02d}"
                                    
                                    return decoded
        except (ValueError, IndexError):
            pass
        
        return None
    
    def _fallback_parsing(self) -> DecodedQRCode:
        """Fallback: just break into segments"""
        
        decoded = DecodedQRCode(
            raw_input=self.raw,
            format_detected="Fallback parsing - no pattern matched"
        )
        
        # Just segment by position
        if len(self.raw) >= 2:
            decoded.type_code = self.raw[0:2]
        if len(self.raw) >= 10:
            decoded.year = int(self.raw[2:6]) if self.raw[2:6].isdigit() else None
            decoded.month = int(self.raw[6:8]) if self.raw[6:8].isdigit() else None
            decoded.day = int(self.raw[8:10]) if self.raw[8:10].isdigit() else None
        if len(self.raw) >= 18:
            decoded.identifier = self.raw[12:18]
        if len(self.raw) >= 26:
            decoded.checksum = self.raw[18:26]
        
        return decoded
    
    def validate_checksum(self) -> Dict[str, Any]:
        """Validate checksum using multiple methods"""
        
        if not self.decoded.checksum:
            return {'error': 'No checksum found in decoded data'}
        
        data_portion = self.raw[:-8]
        checksum_expected = self.decoded.checksum
        
        results = {
            'expected_checksum': checksum_expected,
            'data_portion': data_portion,
            'methods_tested': {}
        }
        
        # Method 1: CRC-32
        crc32_result = zlib.crc32(data_portion.encode()) & 0xffffffff
        crc32_hex = f'{crc32_result:08X}'
        results['methods_tested']['crc32'] = {
            'calculated': crc32_hex,
            'valid': crc32_hex == checksum_expected,
            'description': 'CRC-32 cyclic redundancy check'
        }
        
        # Method 2: MD5 truncated
        md5_hash = hashlib.md5(data_portion.encode()).hexdigest()[:8].upper()
        results['methods_tested']['md5_truncated'] = {
            'calculated': md5_hash,
            'valid': md5_hash == checksum_expected,
            'description': 'MD5 hash first 8 characters'
        }
        
        # Method 3: SHA1 truncated
        sha1_hash = hashlib.sha1(data_portion.encode()).hexdigest()[:8].upper()
        results['methods_tested']['sha1_truncated'] = {
            'calculated': sha1_hash,
            'valid': sha1_hash == checksum_expected,
            'description': 'SHA1 hash first 8 characters'
        }
        
        # Method 4: SHA256 truncated
        sha256_hash = hashlib.sha256(data_portion.encode()).hexdigest()[:8].upper()
        results['methods_tested']['sha256_truncated'] = {
            'calculated': sha256_hash,
            'valid': sha256_hash == checksum_expected,
            'description': 'SHA256 hash first 8 characters'
        }
        
        # Method 5: Simple checksum (sum of bytes)
        checksum_sum = sum(ord(c) for c in data_portion) & 0xFFFFFFFF
        checksum_sum_hex = f'{checksum_sum:08X}'
        results['methods_tested']['simple_sum'] = {
            'calculated': checksum_sum_hex,
            'valid': checksum_sum_hex == checksum_expected,
            'description': 'Simple byte summation'
        }
        
        # Determine if valid
        valid_methods = [m for m, v in results['methods_tested'].items() if v['valid']]
        results['is_valid'] = len(valid_methods) > 0
        results['valid_methods'] = valid_methods
        
        self.validation_results = results
        
        if results['is_valid']:
            self.decoded.validation_status = f"Valid ({', '.join(valid_methods)})"
        else:
            self.decoded.validation_status = "No matching checksum algorithm"
        
        return results
    
    def to_sql_query(self, table_name: str = "invoices") -> str:
        """Generate SQL query to find matching records in Cegid Y2"""
        
        queries = []
        
        # Query 1: By date and identifier
        if self.decoded.date_extracted and self.decoded.identifier:
            queries.append(f"""
-- Search by date and identifier
SELECT * FROM {table_name}
WHERE issue_date = '{self.decoded.date_extracted}'
  AND (customer_id LIKE '%{self.decoded.identifier}%' 
       OR invoice_number LIKE '%{self.decoded.identifier}%')
LIMIT 10;
""")
        
        # Query 2: By invoice number
        if self.raw:
            queries.append(f"""
-- Search by full reference code
SELECT * FROM {table_name}
WHERE invoice_number = '{self.raw}'
   OR reference_code = '{self.raw}'
   OR qr_code = '{self.raw}'
LIMIT 5;
""")
        
        # Query 3: By type and date
        if self.decoded.date_extracted:
            queries.append(f"""
-- Search by date range
SELECT * FROM {table_name}
WHERE issue_date >= '{self.decoded.date_extracted}'
  AND issue_date < DATE('{self.decoded.date_extracted}') + INTERVAL 1 DAY
ORDER BY created_at DESC
LIMIT 20;
""")
        
        return "\n".join(queries)
    
    def to_dict(self) -> Dict[str, Any]:
        """Export as dictionary"""
        
        return {
            'raw_input': self.raw,
            'decoded': asdict(self.decoded),
            'checksum_validation': self.validation_results,
            'sql_queries': self.to_sql_query()
        }
    
    def to_json(self, indent: int = 2) -> str:
        """Export as JSON"""
        return json.dumps(self.to_dict(), indent=indent)
    
    def print_report(self) -> None:
        """Print formatted analysis report"""
        
        print("\n" + "="*70)
        print("QR CODE REVERSE ENGINEERING REPORT")
        print("="*70)
        
        print(f"\nRaw Input: {self.raw}")
        print(f"Length: {len(self.raw)} characters")
        
        print("\n--- DECODED FIELDS ---")
        print(f"Type Code: {self.decoded.type_code}")
        print(f"Date: {self.decoded.date_extracted}")
        if self.decoded.sequence_or_hour is not None:
            print(f"Hour/Sequence: {self.decoded.sequence_or_hour:02d}")
        print(f"Identifier: {self.decoded.identifier}")
        print(f"Checksum: {self.decoded.checksum}")
        print(f"Format: {self.decoded.format_detected}")
        
        if self.validation_results:
            print("\n--- CHECKSUM VALIDATION ---")
            print(f"Expected: {self.validation_results['expected_checksum']}")
            
            for method, result in self.validation_results['methods_tested'].items():
                status = "✓ VALID" if result['valid'] else "✗ Invalid"
                print(f"  {method}: {result['calculated']} {status}")
            
            print(f"\nStatus: {self.decoded.validation_status}")
        
        print("\n--- EXTRACTED DATA ---")
        print(f"Formatted Date: {self.decoded.date_extracted}")
        print(f"Reference ID: {self.decoded.identifier}")
        
        print("\n" + "="*70)


def main():
    """Example usage"""
    
    # Your QR code
    qr_hex = "A22025042139CA0A0F9B1AC68F"
    
    # Decode
    decoder = QRCodeDecoder(qr_hex)
    decoder.decode()
    
    # Validate
    decoder.validate_checksum()
    
    # Print report
    decoder.print_report()
    
    # Export
    print("\nJSON Export:")
    print(decoder.to_json())
    
    # SQL Queries
    print("\nSQL Queries for Cegid Y2:")
    print(decoder.to_sql_query())


if __name__ == "__main__":
    main()
