import hashlib

filename ="sample.txt"

with open(filename, "rb") as file:
    file_data = file.read()

hash_value = hashlib.sha256(file_data).hexdigest()

print("File Hash:")
print(hash_value)