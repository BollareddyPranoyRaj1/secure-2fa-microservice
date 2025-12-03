#!/usr/bin/env python3

import os
from datetime import datetime
from totp_utils import generate_totp_code

try:
    with open('/data/seed.txt', 'r') as f:
        hex_seed = f.read().strip()
    
    code = generate_totp_code(hex_seed)
    timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    output = f"[{timestamp}] - 2FA Code: {code}"
    
    print(output)
    
    with open('/cron/last_code.txt', 'a') as f:
        f.write(output + '\n')
        
except FileNotFoundError:
    print("Error: /data/seed.txt not found")
except Exception as e:
    print(f"Error: {e}")
