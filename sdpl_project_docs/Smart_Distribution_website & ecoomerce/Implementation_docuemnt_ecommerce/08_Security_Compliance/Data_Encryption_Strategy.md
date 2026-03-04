# Data Encryption Strategy

## Smart Distribution E-Commerce Platform

**Document Information:**
| Field | Value |
|-------|-------|
| Document ID | SEC-CRYPT-001 |
| Version | 1.0 |
| Date | February 8, 2026 |
| Author | Smart Distribution Security Team |
| Status | Approved |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Encryption Architecture](#encryption-architecture)
3. [Encryption at Rest](#encryption-at-rest)
4. [Encryption in Transit](#encryption-in-transit)
5. [Key Management](#key-management)
6. [Database Encryption](#database-encryption)
7. [Application-Level Encryption](#application-level-encryption)
8. [Payment Data Encryption](#payment-data-encryption)
9. [Backup Encryption](#backup-encryption)
10. [Implementation Guide](#implementation-guide)

---

## 1. Executive Summary

### 1.1 Purpose

This document defines the comprehensive data encryption strategy for the Smart Distribution E-Commerce Platform, ensuring protection of sensitive data throughout its lifecycle.

### 1.2 Encryption Standards

| Data State | Algorithm | Key Length | Standard |
|------------|-----------|------------|----------|
| **At Rest** | AES-256-GCM | 256-bit | NIST FIPS 197 |
| **In Transit** | TLS 1.3 | 256-bit | RFC 8446 |
| **Database** | AES-256-CTR | 256-bit | Transparent Data Encryption |
| **Backups** | AES-256-GCM | 256-bit | AES-NI accelerated |
| **Passwords** | Argon2id | - | OWASP recommended |

---

## 2. Encryption Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       ENCRYPTION ARCHITECTURE                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                     DATA IN TRANSIT                                  │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │   Client     │──│   TLS 1.3    │──│   Server     │              │   │
│  │  │   Browser    │  │   (HTTPS)    │  │   (Nginx)    │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  │  Certificate: ECDSA P-256                                           │   │
│  │  Cipher: TLS_AES_256_GCM_SHA384                                     │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                     DATA AT REST                                     │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │  PostgreSQL  │  │    Redis     │  │   File       │              │   │
│  │  │  (TDE)       │  │   (TLS)      │  │   Storage    │              │   │
│  │  │  AES-256     │  │   AES-256    │  │   AES-256    │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                  APPLICATION ENCRYPTION                              │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │    PII       │  │   Payment    │  │   Secrets    │              │   │
│  │  │  (AES-256)   │  │   (Token)    │  │   (AES-256)  │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    KEY MANAGEMENT                                    │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │   │
│  │  │   HSM/KMS    │  │   Key        │  │   Rotation   │              │   │
│  │  │  (AWS KMS)   │  │   Hierarchy  │  │   Policy     │              │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Encryption at Rest

### 3.1 Database Encryption

```python
# PostgreSQL Transparent Data Encryption setup

class DatabaseEncryption:
    """PostgreSQL TDE configuration"""
    
    @staticmethod
    def setup_encryption():
        """Configure PostgreSQL encryption"""
        sql_commands = """
        -- Enable pgcrypto extension
        CREATE EXTENSION IF NOT EXISTS pgcrypto;
        
        -- Create encrypted column function
        CREATE OR REPLACE FUNCTION encrypt_column(data TEXT, key TEXT)
        RETURNS BYTEA AS $$
        BEGIN
            RETURN pgp_sym_encrypt(data, key, 'cipher-algo=aes256');
        END;
        $$ LANGUAGE plpgsql;
        
        -- Create decryption function
        CREATE OR REPLACE FUNCTION decrypt_column(encrypted_data BYTEA, key TEXT)
        RETURNS TEXT AS $$
        BEGIN
            RETURN pgp_sym_decrypt(encrypted_data, key);
        END;
        $$ LANGUAGE plpgsql;
        """
        return sql_commands


# Odoo Encrypted Field Implementation
from odoo import models, fields
from cryptography.fernet import Fernet
import base64

class EncryptedChar(fields.Char):
    """Encrypted character field"""
    
    type = 'encrypted_char'
    
    def __init__(self, string=None, **kwargs):
        self.encryption_key = kwargs.pop('encryption_key', None)
        super().__init__(string=string, **kwargs)
    
    def convert_to_cache(self, value, record, validate=True):
        if value and not self._is_encrypted(value):
            return self._encrypt(value, record)
        return value
    
    def convert_to_record(self, value, record):
        if value and self._is_encrypted(value):
            return self._decrypt(value, record)
        return value
    
    def _get_key(self, record):
        """Get encryption key for record"""
        if self.encryption_key:
            return self.encryption_key
        # Use environment master key
        master_key = record.env['ir.config_parameter'].sudo().get_param(
            'sd.encryption.master_key'
        )
        return base64.urlsafe_b64encode(master_key.encode()[:32].ljust(32, b'0'))
    
    def _encrypt(self, value, record):
        """Encrypt value using Fernet"""
        key = self._get_key(record)
        f = Fernet(key)
        return f.encrypt(value.encode()).decode()
    
    def _decrypt(self, value, record):
        """Decrypt value using Fernet"""
        key = self._get_key(record)
        f = Fernet(key)
        return f.decrypt(value.encode()).decode()
    
    def _is_encrypted(self, value):
        """Check if value is already encrypted"""
        try:
            if isinstance(value, str):
                # Fernet tokens start with 'gAAAA'
                return value.startswith('gAAAA')
        except:
            pass
        return False
```

### 3.2 File Storage Encryption

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

class FileEncryption:
    """Encrypt files before storage"""
    
    def __init__(self, master_key: bytes):
        """Initialize with 256-bit master key"""
        self.master_key = master_key
    
    def encrypt_file(self, file_path: str, output_path: str = None) -> str:
        """Encrypt file using AES-256-GCM"""
        # Generate random nonce
        nonce = os.urandom(12)
        
        # Create AES-GCM cipher
        aesgcm = AESGCM(self.master_key)
        
        # Read and encrypt file
        with open(file_path, 'rb') as f:
            plaintext = f.read()
        
        # Encrypt with associated data (filename for integrity)
        associated_data = os.path.basename(file_path).encode()
        ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data)
        
        # Write encrypted file
        output_path = output_path or f"{file_path}.enc"
        with open(output_path, 'wb') as f:
            # Store nonce + ciphertext
            f.write(nonce + ciphertext)
        
        return output_path
    
    def decrypt_file(self, encrypted_path: str, output_path: str) -> str:
        """Decrypt file"""
        aesgcm = AESGCM(self.master_key)
        
        with open(encrypted_path, 'rb') as f:
            data = f.read()
        
        # Extract nonce and ciphertext
        nonce = data[:12]
        ciphertext = data[12:]
        
        # Decrypt
        associated_data = os.path.basename(output_path).encode()
        plaintext = aesgcm.decrypt(nonce, ciphertext, associated_data)
        
        # Write decrypted file
        with open(output_path, 'wb') as f:
            f.write(plaintext)
        
        return output_path
```

---

## 4. Encryption in Transit

### 4.1 TLS Configuration

```nginx
# nginx/ssl.conf

# TLS 1.3 only
ssl_protocols TLSv1.3;
ssl_prefer_server_ciphers off;

# Modern cipher suites
ssl_ciphers TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256;

# Certificate and key
ssl_certificate /etc/ssl/certs/smartdistribution.crt;
ssl_certificate_key /etc/ssl/private/smartdistribution.key;

# OCSP Stapling
ssl_stapling on;
ssl_stapling_verify on;
ssl_trusted_certificate /etc/ssl/certs/chain.pem;

# Session configuration
ssl_session_timeout 1d;
ssl_session_cache shared:SSL:50m;
ssl_session_tickets off;

# Security headers
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
add_header X-Frame-Options DENY always;
add_header X-Content-Type-Options nosniff always;

# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name _;
    return 301 https://$host$request_uri;
}

# HTTPS server
server {
    listen 443 ssl http2;
    server_name shop.smartdistributionbd.com;
    
    # SSL configuration
    include /etc/nginx/ssl.conf;
    
    # Application proxy
    location / {
        proxy_pass http://localhost:8069;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 4.2 Certificate Pinning

```python
import ssl
import hashlib

class CertificatePinning:
    """Certificate pinning for mobile apps"""
    
    # Expected certificate hashes (SHA-256)
    PINNED_CERTS = [
        'sha256/AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA=',  # Primary
        'sha256/BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB=',  # Backup
    ]
    
    @classmethod
    def verify_certificate(cls, cert_der: bytes) -> bool:
        """Verify certificate against pinned hashes"""
        cert_hash = hashlib.sha256(cert_der).digest()
        cert_pin = 'sha256/' + base64.b64encode(cert_hash).decode()
        
        return cert_pin in cls.PINNED_CERTS
    
    @classmethod
    def create_ssl_context(cls) -> ssl.SSLContext:
        """Create SSL context with certificate pinning"""
        context = ssl.create_default_context()
        
        # Custom certificate verification
        def verify_cert(conn, cert, errno, depth, ok):
            if depth == 0:  # Leaf certificate
                cert_der = cert.digest('sha256')
                if not cls.verify_certificate(cert_der):
                    raise ssl.SSLError('Certificate pinning failed')
            return ok
        
        context.set_verify(ssl.CERT_REQUIRED, verify_cert)
        return context
```

---

## 5. Key Management

### 5.1 Key Hierarchy

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         KEY HIERARCHY                                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  Tier 0: Master Key (KEK - Key Encryption Key)                               │
│  ├─ Stored in: AWS KMS / HSM                                                 │
│  ├─ Never leaves secure enclave                                              │
│  └─ Used to encrypt: Data Encryption Keys (DEKs)                             │
│                                                                              │
│  Tier 1: Data Encryption Keys (DEKs)                                         │
│  ├─ Stored in: Encrypted by KEK, stored in database                          │
│  ├─ Rotated: Monthly                                                         │
│  └─ Used to encrypt: Actual data fields                                      │
│                                                                              │
│  Tier 2: Session Keys                                                        │
│  ├─ Stored in: Memory only                                                   │
│  ├─ Rotated: Per session                                                     │
│  └─ Used for: TLS connections                                                │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Key Rotation

```python
from datetime import datetime, timedelta
import secrets

class KeyRotationManager:
    """Manage encryption key rotation"""
    
    ROTATION_INTERVAL_DAYS = 30
    
    def __init__(self, env):
        self.env = env
        self.kms_client = self._init_kms()
    
    def rotate_data_key(self, key_name: str) -> str:
        """Rotate a data encryption key"""
        # Generate new DEK
        new_dek = secrets.token_bytes(32)
        
        # Encrypt DEK with KEK
        encrypted_dek = self._encrypt_with_kek(new_dek)
        
        # Store new key version
        key_record = self.env['sd.encryption.key'].sudo().create({
            'name': key_name,
            'key_version': self._get_next_version(key_name),
            'encrypted_key': encrypted_dek,
            'created_at': datetime.now(),
            'is_active': True,
        })
        
        # Mark old key as deprecated
        self.env['sd.encryption.key'].sudo().search([
            ('name', '=', key_name),
            ('id', '!=', key_record.id)
        ]).write({'is_active': False, 'deprecated_at': datetime.now()})
        
        # Trigger data re-encryption
        self._schedule_reencryption(key_name)
        
        return key_record.key_version
    
    def _schedule_reencryption(self, key_name: str):
        """Schedule background re-encryption job"""
        # Queue Celery task for re-encryption
        from celery import current_app
        current_app.send_task(
            'sd_encryption.reencrypt_data',
            args=[key_name],
            queue='security'
        )
```

---

## 6. Database Encryption

### 6.1 Column-Level Encryption

```python
# models/encrypted_fields.py

class CustomerData(models.Model):
    """Customer data with encrypted sensitive fields"""
    
    _name = 'sd.customer.encrypted'
    _description = 'Customer with encrypted PII'
    
    name = fields.Char(string='Name', required=True)
    
    # Encrypted fields
    phone_encrypted = fields.Char(string='Encrypted Phone')
    email_encrypted = fields.Char(string='Encrypted Email')
    address_encrypted = fields.Text(string='Encrypted Address')
    
    # Virtual (computed) fields for decrypted access
    phone = fields.Char(
        string='Phone',
        compute='_compute_phone',
        inverse='_inverse_phone',
        store=False
    )
    
    email = fields.Char(
        string='Email',
        compute='_compute_email',
        inverse='_inverse_email',
        store=False
    )
    
    def _compute_phone(self):
        """Decrypt phone on access"""
        encryption_service = self.env['sd.encryption.service']
        for record in self:
            if record.phone_encrypted:
                record.phone = encryption_service.decrypt(record.phone_encrypted)
            else:
                record.phone = False
    
    def _inverse_phone(self):
        """Encrypt phone on write"""
        encryption_service = self.env['sd.encryption.service']
        for record in self:
            if record.phone:
                record.phone_encrypted = encryption_service.encrypt(record.phone)
            else:
                record.phone_encrypted = False
```

### 6.2 Transparent Data Encryption (TDE)

```sql
-- PostgreSQL TDE Setup

-- Install pg_crypto extension
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Create table with encrypted columns
CREATE TABLE customer_secure (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    phone_encrypted BYTEA,
    email_encrypted BYTEA,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create view for transparent access
CREATE VIEW customer_view AS
SELECT 
    id,
    name,
    pgp_sym_decrypt(phone_encrypted, current_setting('app.encryption_key')) as phone,
    pgp_sym_decrypt(email_encrypted, current_setting('app.encryption_key')) as email,
    created_at
FROM customer_secure;

-- Function to insert encrypted data
CREATE OR REPLACE FUNCTION insert_customer_secure(
    p_name VARCHAR,
    p_phone VARCHAR,
    p_email VARCHAR
) RETURNS INTEGER AS $$
DECLARE
    v_id INTEGER;
BEGIN
    INSERT INTO customer_secure (name, phone_encrypted, email_encrypted)
    VALUES (
        p_name,
        pgp_sym_encrypt(p_phone, current_setting('app.encryption_key')),
        pgp_sym_encrypt(p_email, current_setting('app.encryption_key'))
    )
    RETURNING id INTO v_id;
    
    RETURN v_id;
END;
$$ LANGUAGE plpgsql;
```

---

## 7. Application-Level Encryption

### 7.1 Encryption Service

```python
# services/encryption_service.py

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
import base64
import os

class EncryptionService:
    """Centralized encryption service"""
    
    def __init__(self, master_key: str = None):
        """Initialize with master key"""
        if master_key is None:
            master_key = os.environ.get('ENCRYPTION_MASTER_KEY')
        
        # Derive 256-bit key
        kdf = PBKDF2(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b'smart_distribution_salt',
            iterations=100000,
        )
        self._key = kdf.derive(master_key.encode())
    
    def encrypt(self, plaintext: str, associated_data: bytes = None) -> str:
        """Encrypt string using AES-256-GCM"""
        if not plaintext:
            return None
        
        aesgcm = AESGCM(self._key)
        nonce = os.urandom(12)
        
        ciphertext = aesgcm.encrypt(
            nonce, 
            plaintext.encode('utf-8'),
            associated_data
        )
        
        # Combine nonce and ciphertext
        encrypted = nonce + ciphertext
        return base64.b64encode(encrypted).decode('utf-8')
    
    def decrypt(self, ciphertext: str, associated_data: bytes = None) -> str:
        """Decrypt string using AES-256-GCM"""
        if not ciphertext:
            return None
        
        try:
            encrypted = base64.b64decode(ciphertext.encode('utf-8'))
            nonce = encrypted[:12]
            ciphertext = encrypted[12:]
            
            aesgcm = AESGCM(self._key)
            plaintext = aesgcm.decrypt(nonce, ciphertext, associated_data)
            
            return plaintext.decode('utf-8')
        except Exception as e:
            raise ValueError(f'Decryption failed: {str(e)}')
    
    def encrypt_dict(self, data: dict, sensitive_fields: list) -> dict:
        """Encrypt specific fields in dictionary"""
        result = data.copy()
        for field in sensitive_fields:
            if field in result and result[field]:
                result[field] = self.encrypt(str(result[field]))
        return result
    
    def decrypt_dict(self, data: dict, sensitive_fields: list) -> dict:
        """Decrypt specific fields in dictionary"""
        result = data.copy()
        for field in sensitive_fields:
            if field in result and result[field]:
                result[field] = self.decrypt(result[field])
        return result
```

---

## 8. Payment Data Encryption

### 8.1 PCI DSS Compliance

```python
class PaymentEncryption:
    """Payment data encryption (PCI DSS compliant)"""
    
    def __init__(self):
        # Use HSM for payment key storage
        self.hsm_client = self._init_hsm()
    
    def tokenize_card(self, card_number: str) -> str:
        """Tokenize card number - never store actual card"""
        # Send to payment gateway for tokenization
        # Return only token
        response = self.payment_gateway.tokenize({
            'card_number': card_number,
        })
        return response['token']
    
    def encrypt_cvv(self, cvv: str) -> str:
        """Encrypt CVV (never store)"""
        # CVV should only be used for authorization
        # Encrypt for transmission only
        return self.hsm_client.encrypt(
            data=cvv,
            key_id='cvv_transient_key',
            transient=True  # Key destroyed after use
        )
    
    def process_payment(self, payment_data: dict):
        """Process payment without storing sensitive data"""
        # 1. Validate input
        self._validate_payment_data(payment_data)
        
        # 2. Tokenize card if needed
        if 'card_number' in payment_data:
            payment_data['card_token'] = self.tokenize_card(
                payment_data.pop('card_number')
            )
        
        # 3. Remove CVV (never stored)
        if 'cvv' in payment_data:
            cvv = payment_data.pop('cvv')
            # Use CVV only for immediate authorization
            auth_result = self.authorize_payment(payment_data, cvv)
        
        # 4. Store only non-sensitive data
        return self.save_payment_record({
            'card_token': payment_data['card_token'],
            'last_four': payment_data.get('last_four'),
            'expiry_month': payment_data.get('expiry_month'),
            'expiry_year': payment_data.get('expiry_year'),
            'card_brand': payment_data.get('card_brand'),
            # NEVER: card_number, cvv, magnetic_strip
        })
```

---

## 9. Backup Encryption

### 9.1 Encrypted Backup Strategy

```python
class EncryptedBackup:
    """Encrypted database and file backups"""
    
    def __init__(self):
        self.encryption_service = EncryptionService()
        self.backup_key = self._get_backup_key()
    
    def create_encrypted_backup(self, backup_type='full'):
        """Create encrypted backup"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"sd_backup_{backup_type}_{timestamp}"
        
        # Create backup
        if backup_type == 'full':
            backup_path = self._create_database_dump()
        else:
            backup_path = self._create_incremental_backup()
        
        # Compress
        compressed_path = self._compress(backup_path)
        
        # Encrypt
        encrypted_path = self.encryption_service.encrypt_file(
            compressed_path,
            output_path=f"{backup_name}.enc"
        )
        
        # Upload to secure storage
        self._upload_to_s3(encrypted_path)
        
        # Cleanup local files
        self._cleanup([backup_path, compressed_path, encrypted_path])
        
        return encrypted_path
    
    def restore_encrypted_backup(self, backup_name: str):
        """Restore from encrypted backup"""
        # Download from S3
        encrypted_path = self._download_from_s3(backup_name)
        
        # Decrypt
        compressed_path = self.encryption_service.decrypt_file(
            encrypted_path,
            output_path=f"{backup_name}.gz"
        )
        
        # Decompress
        backup_path = self._decompress(compressed_path)
        
        # Restore database
        self._restore_database(backup_path)
        
        # Cleanup
        self._cleanup([encrypted_path, compressed_path, backup_path])
```

---

## 10. Implementation Guide

### 10.1 Environment Setup

```bash
# Generate master key
export ENCRYPTION_MASTER_KEY=$(openssl rand -base64 32)

# Store securely (AWS KMS example)
aws kms create-key --description "Smart Distribution Master Key"
aws kms encrypt --key-id alias/sd-master-key --plaintext "$ENCRYPTION_MASTER_KEY"

# PostgreSQL configuration
echo "app.encryption_key = '$ENCRYPTION_MASTER_KEY'" >> /etc/postgresql/15/main/postgresql.conf
```

### 10.2 Testing Encryption

```python
# tests/test_encryption.py
import unittest
from services.encryption_service import EncryptionService

class TestEncryption(unittest.TestCase):
    
    def setUp(self):
        self.service = EncryptionService(master_key='test_key_for_unit_tests_only')
    
    def test_encryption_decryption(self):
        """Test round-trip encryption"""
        plaintext = "Sensitive customer data: +8801712345678"
        
        encrypted = self.service.encrypt(plaintext)
        self.assertIsNotNone(encrypted)
        self.assertNotEqual(encrypted, plaintext)
        
        decrypted = self.service.decrypt(encrypted)
        self.assertEqual(decrypted, plaintext)
    
    def test_different_ciphertexts(self):
        """Verify same plaintext produces different ciphertexts"""
        plaintext = "test data"
        
        encrypted1 = self.service.encrypt(plaintext)
        encrypted2 = self.service.encrypt(plaintext)
        
        self.assertNotEqual(encrypted1, encrypted2)
        
        # But both decrypt to same value
        self.assertEqual(self.service.decrypt(encrypted1), plaintext)
        self.assertEqual(self.service.decrypt(encrypted2), plaintext)
    
    def test_tamper_detection(self):
        """Test that tampering is detected"""
        plaintext = "test data"
        encrypted = self.service.encrypt(plaintext)
        
        # Tamper with ciphertext
        tampered = encrypted[:-5] + 'XXXXX'
        
        with self.assertRaises(ValueError):
            self.service.decrypt(tampered)
```

---

**Document Classification: Confidential**
**© 2026 Smart Distribution (Pvt.) Ltd. All Rights Reserved.**
