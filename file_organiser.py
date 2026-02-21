import os 
import shutil

folder_path="/home/linux/mini_project"

files=os.listdir("/home/linux/mini_project")
print(files)

for file in files:
	file_path=os.path.join(folder_path,file)
	
	if os.path.isdir(file_path):
		continue
	
	name, ext =os.path.splitext(file)
	ext=ext.lower()
	if ext in [".png",".jpg"]:
		dest=os.path.join(folder_path,"Image")
	
	elif ext in [".pdf",".txt"]:
		dest=os.path.join(folder_path,"PDF")
	
	else:
		dest=os.path.join(folder_path,"Other")
	
	if not os.path.exists(dest):
		os.makedirs(dest)
	
	shutil.move(file_path,os.path.join(dest, file))
	
	print("Done")

