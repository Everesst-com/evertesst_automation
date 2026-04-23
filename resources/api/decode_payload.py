import base64
from typing import Dict
import zlib
import json

def decode_payload(encoded_payload) -> Dict:
    """
    Decode a base64-encoded and zlib-compressed payload.
    This function takes an encoded payload, decodes it from base64, decompresses it using zlib, and then parses the resulting string as JSON to return a dictionary.
    Args:
        encoded_payload (str): The base64-encoded and zlib-compressed payload to decode.
    Returns:
        dict: The decoded payload as a dictionary.
    Raises:
        ValueError: If the payload cannot be decoded, decompressed, or parsed as JSON.
    """
    try:
        # Decode the base64-encoded payload
        decoded_bytes = base64.b64decode(encoded_payload)
        
        # Decompress the zlib-compressed data
        decompressed_bytes = zlib.decompress(decoded_bytes)
        
        # Convert the bytes to a string and parse it as JSON
        payload_str = decompressed_bytes.decode('utf-8')
        
        if not payload_str.strip():
            raise ValueError("Decompressed payload is empty")
        
        payload_dict = json.loads(payload_str)
        
        return payload_dict
    except (base64.binascii.Error, zlib.error, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise ValueError(f"Failed to decode payload: {str(e)}")