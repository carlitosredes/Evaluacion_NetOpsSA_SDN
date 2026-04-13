import json

with open("/home/devasc/labs/devnet-src/parsing/myfile.json") as config_file:
	parsed_config=json.load(config_file)
print(type(parsed_config))

token= parsed_config["access_token"]
expira= parsed_config["expires_in"]

print("token: ",token ," expira en: ",expira)
