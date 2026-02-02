# Atlas Runtime - Dynamic Module Loader
import os
import sys
import importlib
from pathlib import Path

# Get the directory of this file
_atlas_dir = Path(__file__).parent

# Import constants
from .constants.constants import *

# Import exceptions
from .exceptions.EncryptionError import EncryptionError
from .exceptions.DecryptionError import DecryptionError

# Import classes
try:
    from .classes.GlobalStorage import GlobalStorage
except ImportError:
    class GlobalStorage:
        def __init__(self, namespace):
            self.data = {}
        def set(self, key, value):
            self.data[key] = value
        def get(self, key, default=None):
            return self.data.get(key, default)

# Import all functions and make them available at module level
from .functions.rm_tree.rm_tree import rm_tree
from .functions.runos.runos import runos
from .functions.run.run import run
from .functions.show.show import show
from .functions.checkpath.checkpath import checkpath
from .functions.readfile.readfile import readfile
from .functions.writefile.writefile import writefile
from .functions.writeapp.writeapp import writeapp
from .functions.writeinline.writeinline import writeinline
from .functions.genpass.genpass import genpass
from .functions.extract.extract import extract
from .functions.encode_binary.encode_binary import encode_binary
from .functions.decode_binary.decode_binary import decode_binary
from .functions.encode_hex.encode_hex import encode_hex
from .functions.decode_hex.decode_hex import decode_hex
from .functions.encode_base64.encode_base64 import encode_base64
from .functions.decode_base64.decode_base64 import decode_base64
# Crypto functions (require argon2 and cryptography)
try:
    from .functions._derive_key._derive_key import _derive_key
    from .functions.encrypt.encrypt import encrypt
    from .functions.decrypt.decrypt import decrypt
    from .functions.encrypt_data.encrypt_data import encrypt_data
    from .functions.decrypt_data.decrypt_data import decrypt_data
    from .functions.encrypt_file.encrypt_file import encrypt_file
    from .functions.decrypt_file.decrypt_file import decrypt_file
except ImportError:
    def encrypt(text, password):
        return "Error: crypto modules not installed"
    def decrypt(encrypted, password):
        return "Error: crypto modules not installed"
    def encrypt_data(plaintext, password, aad=None, time_cost=2, memory_cost=102400, parallelism=8):
        return "Error: crypto modules not installed"
    def decrypt_data(encrypted_data, password, aad=None, time_cost=2, memory_cost=102400, parallelism=8):
        return "Error: crypto modules not installed"
    def encrypt_file(input_path, output_path, password, aad=None, time_cost=2, memory_cost=102400, parallelism=8):
        return "Error: crypto modules not installed"
    def decrypt_file(input_path, output_path, password, aad=None, time_cost=2, memory_cost=102400, parallelism=8):
        return "Error: crypto modules not installed"
    def _derive_key(password, salt, time_cost=2, memory_cost=102400, parallelism=8):
        return "Error: crypto modules not installed"
from .functions.setup_logging.setup_logging import setup_logging
try:
    from .functions.cli.cli import cli
except ImportError:
    def cli():
        return "Error: crypto modules not installed"
# New utility functions
from .functions.sleep.sleep import sleep
from .functions.timestamp.timestamp import timestamp
from .functions.random_int.random_int import random_int
from .functions.random_choice.random_choice import random_choice
from .functions.hash_text.hash_text import hash_text
from .functions.uuid_gen.uuid_gen import uuid_gen
from .functions.json_load.json_load import json_load
from .functions.json_save.json_save import json_save
from .functions.csv_read.csv_read import csv_read
from .functions.csv_write.csv_write import csv_write
# Network functions (require requests)
try:
    from .functions.http_get.http_get import http_get
    from .functions.http_post.http_post import http_post
    from .functions.download_file.download_file import download_file
    from .functions.get_ip.get_ip import get_ip
except ImportError:
    def http_get(url, headers=None):
        return "Error: requests module not installed"
    def http_post(url, data=None, headers=None):
        return "Error: requests module not installed"
    def download_file(url, filepath):
        return "Error: requests module not installed"
    def get_ip():
        return "Error: requests module not installed"
from .functions.zip_files.zip_files import zip_files
from .functions.unzip_files.unzip_files import unzip_files
from .functions.list_files.list_files import list_files
from .functions.file_exists.file_exists import file_exists
from .functions.dir_exists.dir_exists import dir_exists
from .functions.copy_file.copy_file import copy_file
from .functions.move_file.move_file import move_file
from .functions.delete_file.delete_file import delete_file
from .functions.get_size.get_size import get_size
from .functions.send_email.send_email import send_email
from .functions.parse_url.parse_url import parse_url
from .functions.format_date.format_date import format_date
from .functions.days_between.days_between import days_between
from .functions.is_email.is_email import is_email
from .functions.is_url.is_url import is_url
from .functions.validate_json.validate_json import validate_json
from .functions.compress_text.compress_text import compress_text
from .functions.decompress_text.decompress_text import decompress_text
from .functions.backup_file.backup_file import backup_file
from .functions.log_message.log_message import log_message
from .functions.get_env.get_env import get_env
from .functions.set_env.set_env import set_env
from .functions.ping_host.ping_host import ping_host
from .functions.port_scan.port_scan import port_scan
from .functions.system_info.system_info import system_info
from .functions.disk_usage.disk_usage import disk_usage
try:
    from .functions.memory_usage.memory_usage import memory_usage
except ImportError:
    def memory_usage():
        return {'error': 'psutil not installed'}
# Advanced functions
from .functions.base64_encode.base64_encode import base64_encode
from .functions.base64_decode.base64_decode import base64_decode
from .functions.url_encode.url_encode import url_encode
from .functions.url_decode.url_decode import url_decode
from .functions.md5_hash.md5_hash import md5_hash
from .functions.sha1_hash.sha1_hash import sha1_hash
from .functions.sha256_hash.sha256_hash import sha256_hash
from .functions.bcrypt_hash.bcrypt_hash import bcrypt_hash
from .functions.jwt_encode.jwt_encode import jwt_encode
from .functions.jwt_decode.jwt_decode import jwt_decode
from .functions.xml_parse.xml_parse import xml_parse
from .functions.xml_create.xml_create import xml_create
from .functions.yaml_load.yaml_load import yaml_load
from .functions.yaml_save.yaml_save import yaml_save
from .functions.ini_read.ini_read import ini_read
from .functions.ini_write.ini_write import ini_write
from .functions.qr_generate.qr_generate import qr_generate
from .functions.password_strength.password_strength import password_strength
from .functions.text_similarity.text_similarity import text_similarity
from .functions.email_validate.email_validate import email_validate
from .functions.phone_validate.phone_validate import phone_validate
from .functions.credit_card_validate.credit_card_validate import credit_card_validate
from .functions.weather_get.weather_get import weather_get
from .functions.stock_price.stock_price import stock_price
from .functions.crypto_price.crypto_price import crypto_price
from .functions.news_fetch.news_fetch import news_fetch
from .functions.task_schedule.task_schedule import task_schedule
from .functions.notification_send.notification_send import notification_send

# Define what gets exported with 'from atlas import *'
__all__ = [
    # Constants
    'SALT_SIZE', 'NONCE_SIZE', 'DEFAULT_TIME_COST', 'DEFAULT_MEMORY_COST', 'DEFAULT_PARALLELISM',
    # Exceptions
    'EncryptionError', 'DecryptionError',
    # Classes
    'GlobalStorage',
    # Core Functions
    'rm_tree', 'runos', 'run', 'show', 'checkpath', 'readfile', 'writefile', 'writeapp',
    'writeinline', 'genpass', 'extract', 'encode_binary', 'decode_binary', 'encode_hex',
    'decode_hex', 'encode_base64', 'decode_base64', 'encrypt', 'decrypt', 'encrypt_data',
    'decrypt_data', 'encrypt_file', 'decrypt_file', 'setup_logging', 'cli',
    # Utility Functions
    'sleep', 'timestamp', 'random_int', 'random_choice', 'hash_text', 'uuid_gen',
    'json_load', 'json_save', 'csv_read', 'csv_write', 'http_get', 'http_post',
    'zip_files', 'unzip_files', 'list_files', 'file_exists', 'dir_exists', 'copy_file',
    'move_file', 'delete_file', 'get_size', 'download_file', 'send_email', 'parse_url',
    'format_date', 'days_between', 'is_email', 'is_url', 'validate_json', 'compress_text',
    'decompress_text', 'backup_file', 'log_message', 'get_env', 'set_env', 'ping_host',
    'get_ip', 'port_scan', 'system_info', 'disk_usage', 'memory_usage',
    # Advanced Functions
    'base64_encode', 'base64_decode', 'url_encode', 'url_decode', 'md5_hash', 'sha1_hash',
    'sha256_hash', 'bcrypt_hash', 'jwt_encode', 'jwt_decode', 'xml_parse', 'xml_create',
    'yaml_load', 'yaml_save', 'ini_read', 'ini_write', 'qr_generate', 'password_strength',
    'text_similarity', 'email_validate', 'phone_validate', 'credit_card_validate',
    'weather_get', 'stock_price', 'crypto_price', 'news_fetch', 'task_schedule',
    'notification_send',
    # Console objects
    'ce', 'inp'
]

# Initialize console and prompt objects
try:
    from rich.console import Console
    from rich.prompt import Prompt
    ce = Console()
    inp = Prompt()
except ImportError:
    ce = None
    inp = None

# Module initialization check
status = "BASIC"