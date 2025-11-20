import json
from datetime import datetime

def convert_data_format_1(source_data):
    """
    IMPLEMENT: Convert data from format 1 (data-1.json) to the unified format.
    
    Format 1 already uses milliseconds timestamp and has the correct structure,
    so this function mainly validates and passes through the data.
    
    Args:
        source_data: Dictionary containing telemetry data in format 1
        
    Returns:
        Dictionary in the unified target format
    """
    # Format 1 is already in the target format structure
    # We just need to ensure all fields are present and properly formatted
    
    unified_data = {
        "deviceID": source_data.get("deviceID"),
        "deviceType": source_data.get("deviceType"),
        "timestamp": source_data.get("timestamp"),  # Already in milliseconds
        "location": source_data.get("location", {}),
        "data": source_data.get("data", {})
    }
    
    return unified_data


def convert_data_format_2(source_data):
    """
    IMPLEMENT: Convert data from format 2 (data-2.json) to the unified format.
    
    Format 2 uses ISO 8601 timestamp format and has a different structure,
    so we need to:
    1. Convert ISO timestamp to milliseconds
    2. Restructure the device information
    3. Map operationalData fields to data fields
    
    Args:
        source_data: Dictionary containing telemetry data in format 2
        
    Returns:
        Dictionary in the unified target format
    """
    # Extract device information from nested structure
    device_info = source_data.get("device", {})
    
    # Convert ISO 8601 timestamp to milliseconds since epoch
    iso_timestamp = source_data.get("timestamp")
    # Parse ISO format and convert to milliseconds
    dt = datetime.fromisoformat(iso_timestamp.replace('Z', '+00:00'))
    timestamp_ms = int(dt.timestamp() * 1000)
    
    # Map operationalData to data format
    operational_data = source_data.get("operationalData", {})
    unified_telemetry_data = {
        "temperature": operational_data.get("temp"),
        "pressure": operational_data.get("pressure"),
        "humidity": operational_data.get("humidity"),
        "vibration": operational_data.get("vibration"),
        "powerConsumption": operational_data.get("power")
    }
    
    # Create unified format
    unified_data = {
        "deviceID": device_info.get("id"),
        "deviceType": device_info.get("type"),
        "timestamp": timestamp_ms,
        "location": source_data.get("location", {}),
        "data": unified_telemetry_data
    }
    
    return unified_data


def load_json_file(filename):
    """Helper function to load JSON data from a file."""
    with open(filename, 'r') as file:
        return json.load(file)


def save_json_file(filename, data):
    """Helper function to save data to a JSON file."""
    with open(filename, 'w') as file:
        json.dump(data, file, indent=2)


def main():
    """Main function to test the conversion functions."""
    print("=" * 60)
    print("Daikibo Industrials - IIoT Data Integration")
    print("=" * 60)
    print()
    
    # Load the data files
    print("Loading data files...")
    data_1 = load_json_file('data-1.json')
    data_2 = load_json_file('data-2.json')
    expected_result = load_json_file('data-result.json')
    
    print("✓ Data files loaded successfully")
    print()
    
    # Test conversion of format 1
    print("Testing Format 1 conversion...")
    result_1 = convert_data_format_1(data_1)
    print(f"  Device ID: {result_1['deviceID']}")
    print(f"  Timestamp: {result_1['timestamp']} (milliseconds)")
    print()
    
    # Test conversion of format 2
    print("Testing Format 2 conversion...")
    result_2 = convert_data_format_2(data_2)
    print(f"  Device ID: {result_2['deviceID']}")
    print(f"  Timestamp: {result_2['timestamp']} (milliseconds)")
    print()
    
    # Validate results
    print("=" * 60)
    print("Running Tests...")
    print("=" * 60)
    
    # Test 1: Format 1 conversion
    test_1_passed = result_1 == expected_result
    print(f"Test 1 - Format 1 Conversion: {'PASS ✓' if test_1_passed else 'FAIL ✗'}")
    
    # Test 2: Format 2 conversion
    test_2_passed = result_2 == expected_result
    print(f"Test 2 - Format 2 Conversion: {'PASS ✓' if test_2_passed else 'FAIL ✗'}")
    
    # Test 3: Timestamp conversion accuracy
    test_3_passed = result_2['timestamp'] == expected_result['timestamp']
    print(f"Test 3 - Timestamp Conversion: {'PASS ✓' if test_3_passed else 'FAIL ✗'}")
    
    # Test 4: Data field mapping
    test_4_passed = result_2['data'] == expected_result['data']
    print(f"Test 4 - Data Field Mapping: {'PASS ✓' if test_4_passed else 'FAIL ✗'}")
    
    print()
    
    # Overall result
    all_tests_passed = test_1_passed and test_2_passed and test_3_passed and test_4_passed
    
    if all_tests_passed:
        print("=" * 60)
        print("🎉 ALL TESTS PASSED! 🎉")
        print("=" * 60)
        print("Both telemetry formats have been successfully converted")
        print("to the unified format!")
    else:
        print("=" * 60)
        print("❌ SOME TESTS FAILED")
        print("=" * 60)
        if not test_1_passed:
            print("\nFormat 1 conversion issue:")
            print(f"Expected: {expected_result}")
            print(f"Got: {result_1}")
        if not test_2_passed:
            print("\nFormat 2 conversion issue:")
            print(f"Expected: {expected_result}")
            print(f"Got: {result_2}")
    
    print()
    return 0 if all_tests_passed else 1


if __name__ == "__main__":
    exit(main())
