# Add your utilities or helper functions to this file.

import os
from dotenv import load_dotenv, find_dotenv
from cryptography.fernet import Fernet
import logging
import secrets

# these expect to find a .env file at the directory above the lesson.
def load_env():
    _ = load_dotenv(find_dotenv())

def get_openai_api_key():
    load_env()
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if openai_api_key is None:
        logging.error("API key for OpenAI is not set in the environment.")
        raise ValueError("API key for OpenAI is not set in the environment.")
    # Ensure sensitive data is not logged or exposed
    return openai_api_key

def get_serper_api_key():
    load_env()
    serper_api_key = os.getenv("SERPER_API_KEY")
    if serper_api_key is None:
        logging.error("API key for Serper is not set in the environment.")
        raise ValueError("API key for Serper is not set in the environment.")
    # Ensure sensitive data is not logged or exposed
    return serper_api_key

def generate_secure_key():
    return secrets.token_bytes(32)  # Generate a secure random key

def encrypt_api_key(api_key, encryption_key):
    fernet = Fernet(encryption_key)
    encrypted_key = fernet.encrypt(api_key.encode())
    return encrypted_key

def decrypt_api_key(encrypted_key, encryption_key):
    fernet = Fernet(encryption_key)
    try:
        decrypted_key = fernet.decrypt(encrypted_key).decode()
    except Exception as e:
        logging.error("Decryption failed: possible tampering with the encrypted data.")
        raise ValueError("Decryption failed: possible tampering with the encrypted data.") from e
    return decrypted_key

# break line every 80 characters if line is longer than 80 characters
# don't break in the middle of a word
def pretty_print_result(result):
  parsed_result = []
  for line in result.split('\n'):
      if len(line) > 80:
          words = line.split(' ')
          new_line = ''
          for word in words:
              if len(new_line) + len(word) + 1 > 80:
                  parsed_result.append(new_line)
                  new_line = word
              else:
                  if new_line == '':
                      new_line = word
                  else:
                      new_line += ' ' + word
          parsed_result.append(new_line)
      else:
          parsed_result.append(line)
  return "\n".join(parsed_result)