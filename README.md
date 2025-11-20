# Daikibo Industrials - IIoT Data Integration

This project converts telemetry data from two different IIoT (Industrial Internet of Things) formats into a unified format for Daikibo Industrials, a global leader in heavy machinery manufacturing.

## Problem Statement

Daikibo Industrials has infrastructure using devices that stream telemetry data in two different formats:
- **Format 1**: Uses milliseconds timestamps (Unix epoch)
- **Format 2**: Uses ISO 8601 timestamp format with different data structure

This solution unifies both formats into a single standardized format.

## Files

- **data-1.json**: Sample telemetry data in Format 1 (milliseconds timestamp)
- **data-2.json**: Sample telemetry data in Format 2 (ISO 8601 timestamp)
- **data-result.json**: Expected unified format output
- **main.py**: Conversion implementation with automated tests

## Solution Overview

### Format 1 → Unified Format
Format 1 already uses the target structure with milliseconds timestamps, so the conversion primarily validates and passes through the data.

### Format 2 → Unified Format
Format 2 requires three transformations:
1. **Timestamp Conversion**: ISO 8601 (`2021-11-22T14:40:00.000Z`) → milliseconds (`1637592000000`)
2. **Device Structure**: Nested `device.id` and `device.type` → flat `deviceID` and `deviceType`
3. **Field Mapping**: `operationalData.temp` → `data.temperature`, `operationalData.power` → `data.powerConsumption`, etc.

## Running the Project

```bash
python main.py
```

## Expected Output

All tests should pass:
- ✓ Test 1 - Format 1 Conversion
- ✓ Test 2 - Format 2 Conversion
- ✓ Test 3 - Timestamp Conversion
- ✓ Test 4 - Data Field Mapping

## Key Implementation Details

### ISO 8601 to Milliseconds Conversion

The conversion uses Python's `datetime.fromisoformat()` with UTC timezone awareness:

```python
from datetime import datetime

iso_timestamp = "2021-11-22T14:40:00.000Z"
dt = datetime.fromisoformat(iso_timestamp.replace('Z', '+00:00'))
timestamp_ms = int(dt.timestamp() * 1000)
# Result: 1637592000000
```

**Note**: The 'Z' in ISO 8601 format indicates UTC time. It's replaced with '+00:00' for Python compatibility.

## Data Mapping

| Format 2 Field | Unified Format Field |
|----------------|---------------------|
| device.id | deviceID |
| device.type | deviceType |
| timestamp (ISO) | timestamp (milliseconds) |
| operationalData.temp | data.temperature |
| operationalData.pressure | data.pressure |
| operationalData.humidity | data.humidity |
| operationalData.vibration | data.vibration |
| operationalData.power | data.powerConsumption |

## Testing

The solution includes automated tests that verify:
1. Correct conversion of Format 1
2. Correct conversion of Format 2
3. Accurate timestamp conversion from ISO to milliseconds
4. Proper field mapping from operationalData to data structure

All tests must pass before the solution is considered complete.
