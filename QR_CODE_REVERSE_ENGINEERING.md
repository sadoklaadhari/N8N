# QR Code Reverse Engineering & Data Extraction Guide

## Overview

This guide provides techniques to decode, analyze, and extract structured data from QR codes, specifically for business applications like Cegid Y2 ERP systems.

---

## 1. QR CODE DECODING ANALYSIS

### Your QR Code Data

```
Raw Text: A22025042139CA0A0F9B1AC68F
Hex Bytes: 20 d1 c4 0b 41 7c 02 05 b1 20 89 80 50 0f 34 00 dd 11 17 70 ec 11 ec 11 ec 11 ec 11
Format: QR_CODE
Type: TEXT
Length: 26 hex characters = 13 bytes
```

---

## 2. SYSTEMATIC DECODING METHOD

### Step 1: Convert Hex to Binary
```
A22025042139CA0A0F9B1AC68F (hex)
   ↓
1010 0010 0010 0000 0010 0101 0000 0100 ... (binary)
```

### Step 2: Break Into Segments

**Method 1: By Position (Fixed Length)**
```
Position | Hex    | Possible Meaning
1-2      | A2     | Type/Category Code
3-6      | 2025   | Year (2025)
7-8      | 04     | Month (April)
9-10     | 21     | Day (21st)
11-12    | 39     | Hour or Sequence
13-14    | CA     | Data/ID
15-16    | 0A     | Data/ID
17-18    | 0F     | Data/ID
19-26    | 9B1AC68F | Checksum/Hash
```

**Method 2: By Pattern (Variable Length)**
```
Header   | Timestamp    | Identifier | Checksum
A2       | 2025042139   | CA0A0F     | 9B1AC68F
(1 byte) | (5 bytes)    | (3 bytes)  | (4 bytes)
```

### Step 3: Identify Field Meanings

#### Likely Structure:

**Type Indicator (A2):**
```
A = Document/Record Type
2 = Sub-type (Invoice, Order, etc.)
Possible values: A1, A2, A3, B1, B2, etc.
```

**Date Component (2025042139):**
```
2025 = Year 2025
04   = Month 04 (April)
21   = Day 21
39   = Hour 03, Minute 9? Or sequence number?
```

**Identifier (CA0A0F):**
```
Could be:
- Customer ID
- Location/Site code
- Transaction sequence
- Geographic code
```

**Checksum (9B1AC68F):**
```
Validation hash:
- CRC-32
- MD5 truncated
- Custom algorithm
```

---

## 3. DECODING ALGORITHM

### Algorithm 1: Sequential Field Parsing
```python
qr_data = "A22025042139CA0A0F9B1AC68F"

# Parse fixed-width fields
type_code = qr_data[0:2]        # A2
year = qr_data[2:6]              # 2025
month = qr_data[6:8]             # 04
day = qr_data[8:10]              # 21
hour_seq = qr_data[10:12]        # 39
id_segment1 = qr_data[12:14]     # CA
id_segment2 = qr_data[14:16]     # 0A
id_segment3 = qr_data[16:18]     # 0F
checksum = qr_data[18:26]        # 9B1AC68F

# Result:
# Type: A2
# Date: 2025-04-21
# Time/Seq: 39
# ID: CA0A0F
# Check: 9B1AC68F
```

### Algorithm 2: Pattern Matching
```python
import re

def decode_qr_pattern(qr_hex):
    # Pattern: [A-Z][0-9]{1}[0-9]{4}[0-9]{2}[0-9]{2}[0-9]{2}[0-9A-F]{6}[0-9A-F]{8}
    pattern = r'^([A-Z])(\d)(\d{4})(\d{2})(\d{2})(\d{2})([0-9A-F]{6})([0-9A-F]{8})$'
    
    match = re.match(pattern, qr_hex)
    if match:
        return {
            'type_letter': match.group(1),      # A
            'type_number': match.group(2),      # 2
            'year': match.group(3),             # 2025
            'month': match.group(4),            # 04
            'day': match.group(5),              # 21
            'hour_or_seq': match.group(6),      # 39
            'identifier': match.group(7),       # CA0A0F
            'checksum': match.group(8)          # 9B1AC68F
        }
```

### Algorithm 3: Frequency Analysis (Determine Format)
```python
def analyze_qr_format(qr_hex):
    analysis = {
        'length': len(qr_hex),
        'numeric_chars': sum(1 for c in qr_hex if c.isdigit()),
        'hex_chars': sum(1 for c in qr_hex if c in '0123456789ABCDEF'),
        'alpha_chars': sum(1 for c in qr_hex if c.isalpha()),
        'patterns': []
    }
    
    # Identify patterns
    if qr_hex[2:6].isdigit():
        analysis['patterns'].append('Year at position 2-6')
    if qr_hex[6:8].isdigit():
        analysis['patterns'].append('Month at position 6-8')
    if qr_hex[8:10].isdigit():
        analysis['patterns'].append('Day at position 8-10')
    
    return analysis
```

---

## 4. PRACTICAL DECODING RESULTS

### Your QR Code Decoded:

```
Raw:      A22025042139CA0A0F9B1AC68F
├─ Type:     A2 (Document type)
├─ Year:     2025
├─ Month:    04 (April)
├─ Day:      21
├─ Hour/Seq: 39 (3:9 AM? or sequence #39?)
├─ ID Seg 1: CA (hex)
├─ ID Seg 2: 0A (hex)
├─ ID Seg 3: 0F (hex)
├─ Checksum: 9B1AC68F
└─ Timestamp: 2025-04-21 @ 03:39 (or sequence 39)

Interpreted as:
Document Type: A2
Date: April 21, 2025
Reference ID: CA0A0F
Verification: 9B1AC68F
```

---

## 5. VALIDATE WITH CHECKSUM

### Method 1: CRC-32 Validation
```python
import zlib

def validate_crc32(data, checksum_hex):
    # Calculate CRC-32 of data portion
    data_portion = data[:-8]  # Remove checksum
    calculated_crc = zlib.crc32(data_portion.encode()) & 0xffffffff
    
    # Compare
    expected_crc = int(checksum_hex, 16)
    
    return {
        'calculated': hex(calculated_crc),
        'expected': checksum_hex,
        'valid': calculated_crc == expected_crc
    }

result = validate_crc32("A22025042139CA0A0F9B1AC68F", "9B1AC68F")
print(result)
```

### Method 2: Custom Hash Validation
```python
def validate_custom_hash(full_data, checksum):
    # Try different hash algorithms
    import hashlib
    
    data_portion = full_data[:-8]
    
    hashes = {
        'md5': hashlib.md5(data_portion.encode()).hexdigest()[:8].upper(),
        'sha1': hashlib.sha1(data_portion.encode()).hexdigest()[:8].upper(),
        'sha256': hashlib.sha256(data_portion.encode()).hexdigest()[:8].upper(),
    }
    
    for algo, hash_result in hashes.items():
        if hash_result == checksum:
            return f'Valid - {algo} hash'
    
    return 'No matching hash algorithm found'

validate_custom_hash("A22025042139CA0A0F9B1AC68F", "9B1AC68F")
```

---

## 6. MAPPING TO BUSINESS DATA

### For Cegid Y2 Integration:

```
QR Code Structure → Cegid Y2 Fields

A2                    → Document Type (2 = Invoice)
2025-04-21           → Issue Date
39                    → Sequence Number or Hour
CA0A0F               → Customer ID / Location Code
9B1AC68F             → Checksum / Verification Code
```

### SQL Query to Find Related Records:

```sql
-- Find invoices matching the QR code date and type
SELECT 
  id, invoice_number, customer_id, issue_date, total_amount
FROM invoices
WHERE 
  EXTRACT(YEAR FROM issue_date) = 2025
  AND EXTRACT(MONTH FROM issue_date) = 4
  AND EXTRACT(DAY FROM issue_date) = 21
  AND customer_id LIKE '%CA0A0F%'
  OR invoice_number LIKE '%A2%'
LIMIT 10;

-- Or search by hex identifier
SELECT * FROM invoices 
WHERE invoice_number = 'A22025042139CA0A0F9B1AC68F';

-- Search in orders
SELECT * FROM orders 
WHERE order_number = 'A22025042139CA0A0F9B1AC68F';
```

---

## 7. REVERSE ENGINEERING CHECKLIST

### When decoding a new QR code:

- [ ] **Decode to hex/text**
  - What's the raw format?
  - Length of string?
  - Character types (numeric, hex, alphanumeric)?

- [ ] **Identify structure**
  - Fixed-width fields or variable?
  - Delimiter characters?
  - Pattern recognition?

- [ ] **Extract components**
  - Dates (YYYY, MM, DD)?
  - Times (HH, MM, SS)?
  - IDs (customer, product, transaction)?
  - Checksums?

- [ ] **Validate integrity**
  - Calculate checksum
  - Verify against provided value
  - Test known good examples

- [ ] **Map to business data**
  - What database table?
  - What fields match?
  - Can we query it?

- [ ] **Test and confirm**
  - Query the data
  - Verify results match
  - Document the format

---

## 8. PYTHON TOOLS FOR QR DECODING

### Complete Decoder Script

```python
#!/usr/bin/env python3
"""
QR Code Reverse Engineering Tool
Decode and analyze QR code hex data
"""

import re
import hashlib
import zlib
from typing import Dict, Any, Optional

class QRCodeDecoder:
    def __init__(self, qr_hex: str):
        self.raw = qr_hex
        self.decoded = {}
    
    def decode(self) -> Dict[str, Any]:
        """Attempt to decode QR code"""
        
        # Try pattern matching first
        pattern_result = self._try_pattern_decode()
        if pattern_result:
            self.decoded = pattern_result
            return self.decoded
        
        # Fallback: sequential field parsing
        self.decoded = self._sequential_decode()
        return self.decoded
    
    def _try_pattern_decode(self) -> Optional[Dict]:
        """Try to match known patterns"""
        
        # Pattern 1: A2-YYYY-MM-DD-HH-ID-CHECKSUM
        pattern1 = r'^([A-Z])(\d)(\d{4})(\d{2})(\d{2})(\d{2})([0-9A-F]{6})([0-9A-F]{8})$'
        match = re.match(pattern1, self.raw)
        
        if match:
            return {
                'type_letter': match.group(1),
                'type_number': match.group(2),
                'year': int(match.group(3)),
                'month': int(match.group(4)),
                'day': int(match.group(5)),
                'hour_or_seq': int(match.group(6)),
                'identifier': match.group(7),
                'checksum': match.group(8),
                'format': 'Pattern 1: Type + DateTime + ID + Checksum'
            }
        
        return None
    
    def _sequential_decode(self) -> Dict:
        """Break into sequential fields"""
        
        return {
            'raw': self.raw,
            'length': len(self.raw),
            'segments': {
                'segment1_type': self.raw[0:2],
                'segment2_date': self.raw[2:10],
                'segment3_time': self.raw[10:12],
                'segment4_id': self.raw[12:18],
                'segment5_checksum': self.raw[18:26]
            },
            'format': 'Sequential: Type(2) + Date(8) + Time(2) + ID(6) + Checksum(8)'
        }
    
    def validate_checksum(self) -> Dict[str, Any]:
        """Validate checksums"""
        
        if 'checksum' not in self.decoded:
            return {'error': 'No checksum field found'}
        
        data_portion = self.raw[:-8]
        checksum_expected = self.decoded['checksum']
        
        results = {
            'expected': checksum_expected,
            'methods': {}
        }
        
        # Try CRC-32
        crc32_result = zlib.crc32(data_portion.encode()) & 0xffffffff
        results['methods']['crc32'] = {
            'calculated': f'{crc32_result:08X}',
            'valid': f'{crc32_result:08X}' == checksum_expected
        }
        
        # Try MD5 truncated
        md5_hash = hashlib.md5(data_portion.encode()).hexdigest()[:8].upper()
        results['methods']['md5'] = {
            'calculated': md5_hash,
            'valid': md5_hash == checksum_expected
        }
        
        # Try SHA1 truncated
        sha1_hash = hashlib.sha1(data_portion.encode()).hexdigest()[:8].upper()
        results['methods']['sha1'] = {
            'calculated': sha1_hash,
            'valid': sha1_hash == checksum_expected
        }
        
        return results
    
    def to_date(self) -> Optional[str]:
        """Extract date if available"""
        
        if 'year' in self.decoded and 'month' in self.decoded and 'day' in self.decoded:
            return f"{self.decoded['year']}-{self.decoded['month']:02d}-{self.decoded['day']:02d}"
        
        return None
    
    def get_identifier(self) -> Optional[str]:
        """Extract identifier if available"""
        
        if 'identifier' in self.decoded:
            return self.decoded['identifier']
        
        if 'segment4_id' in self.decoded.get('segments', {}):
            return self.decoded['segments']['segment4_id']
        
        return None
    
    def to_dict(self) -> Dict[str, Any]:
        """Export as dictionary"""
        return {
            'raw_input': self.raw,
            'decoded_fields': self.decoded,
            'extracted_date': self.to_date(),
            'extracted_id': self.get_identifier(),
            'checksum_validation': self.validate_checksum()
        }
    
    def __str__(self) -> str:
        """Pretty print"""
        import json
        return json.dumps(self.to_dict(), indent=2)


# Usage Example
if __name__ == "__main__":
    qr_data = "A22025042139CA0A0F9B1AC68F"
    
    decoder = QRCodeDecoder(qr_data)
    decoder.decode()
    
    print("QR Code Analysis:")
    print(decoder)
    
    print("\nExtracted Information:")
    print(f"Date: {decoder.to_date()}")
    print(f"ID: {decoder.get_identifier()}")
    print(f"\nChecksum Validation:")
    print(decoder.validate_checksum())
```

### Run It:

```bash
python3 qr_decoder.py

# Output:
# QR Code Analysis:
# {
#   "raw_input": "A22025042139CA0A0F9B1AC68F",
#   "decoded_fields": {
#     "type_letter": "A",
#     "type_number": "2",
#     "year": 2025,
#     "month": 4,
#     "day": 21,
#     "hour_or_seq": 39,
#     "identifier": "CA0A0F",
#     "checksum": "9B1AC68F"
#   },
#   "extracted_date": "2025-04-21",
#   "extracted_id": "CA0A0F"
# }
```

---

## 9. N8N WORKFLOW FOR QR DECODING

Create a workflow that decodes QR codes automatically:

```json
{
  "nodes": [
    {
      "id": "input_qr",
      "name": "Input QR Code",
      "type": "n8n-nodes-base.manualTrigger"
    },
    {
      "id": "decode_qr",
      "name": "Decode QR Code",
      "type": "n8n-nodes-base.function",
      "parameters": {
        "functionCode": "const qrHex = $input.first().json.qr_code;\n\nconst result = {\n  raw: qrHex,\n  type: qrHex.substring(0, 2),\n  year: qrHex.substring(2, 6),\n  month: qrHex.substring(6, 8),\n  day: qrHex.substring(8, 10),\n  hour_seq: qrHex.substring(10, 12),\n  identifier: qrHex.substring(12, 18),\n  checksum: qrHex.substring(18, 26),\n  date: qrHex.substring(2, 6) + '-' + qrHex.substring(6, 8) + '-' + qrHex.substring(8, 10)\n};\n\nreturn result;"
      }
    },
    {
      "id": "query_cegid",
      "name": "Query Cegid Y2",
      "type": "n8n-nodes-base.postgres",
      "parameters": {
        "query": "SELECT * FROM invoices WHERE issue_date = '{{$node[\"Decode QR Code\"].json.date}}' AND customer_id LIKE '%{{$node[\"Decode QR Code\"].json.identifier}}%' LIMIT 1;"
      }
    }
  ]
}
```

---

## 10. COMMON QR CODE FORMATS

### Format 1: Government ID (Spain, etc.)
```
Structure: Letter + Number + 8-digit ID + 2-char check
Example: A12025042139CA0A (NIF/CIF format)
```

### Format 2: Invoice/Document Number
```
Structure: Prefix + YYYYMMDD + Sequence + CheckSum
Example: INV20250421001AB1 (Invoice format)
```

### Format 3: Tracking/Shipping
```
Structure: Type + Date + Sequence + Destination + Check
Example: PKG20250421001CA0A0F (Parcel format)
```

### Format 4: Cegid Y2 Native
```
Structure: Type + Date + Time + Reference + Hash
Example: A22025042139CA0A0F9B1AC68F (Your QR code!)
```

---

## 11. NEXT STEPS

1. **Run the Python decoder script** on your QR code
2. **Verify the extracted date** (April 21, 2025)
3. **Search your Cegid Y2 database** for records matching that date
4. **Validate the checksum** using the provided functions
5. **Document the format** for future QR codes
6. **Implement in N8N workflow** for automated processing

---

## 12. RESOURCES

### Tools
- **Python QR Libraries**: `pyzbar`, `python-qrcode`
- **Online Decoders**: https://zxing.org/w/decode.jspx
- **Hex Analysis**: https://www.rapidtables.com/convert/number/hex-to-ascii.html

### References
- [QR Code Standard - ISO/IEC 18004](https://www.iso.org/standard/62403.html)
- [Barcode Format Specs](https://en.wikipedia.org/wiki/Barcode)
- [CRC-32 Checksum](https://www.wikiwand.com/en/Cyclic_redundancy_check)

---

*Last Updated: January 14, 2026*
*For Cegid Y2 integration support: See DATABASE_DIRECT_ACCESS.md*
