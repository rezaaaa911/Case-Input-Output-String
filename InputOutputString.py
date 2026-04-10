words = "UNIVERSITAS NUSA PUTRA SUKABUMI"
print(words[17:22].lower(), words[12:16].lower()) # output : putra nusa

split_words = words.split() #output : ['UNIVERSITAS' 'NUSA' 'PUTRA' 'SUKABUMI']
print(split_words[2].lower(),split_words[1].lower())

reverse_arr = split_words[::-1] #output : ['SUKABUMI' 'PUTRA' 'NUSA' 'UNIVERSITAS']
print(" ".join(reverse_arr[1:3]).lower())

# Menghilangkan suatu huruf
print(words.replace("U","")) # output : NIVERSITAS NSA PTRA SKABMI

# Mengambil huruf pertama
print(f"{split_words[0][0]}{split_words[1][0]}{split_words[2][0]}{split_words[3][0]}")
# output : UNPS

# Menampilkan huruf random
print(f"{split_words[0][-3:]} {split_words[1][-2:]}{split_words[2][0:2]} {split_words[3][-4:]}")
# output : TAS SAPU BUMI
