import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey There! My name is Om Patel"

tokens = enc.encode(text)

print("Encded Tokens",tokens)
print("="*50)
print("Decoded Tokens",enc.decode(tokens))