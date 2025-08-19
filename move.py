import os
import shutil

for file in os.listdir("/home/husain/Public/Data_Project/Pandas-Data-Science-Tasks"):
	if os.path.isdir(file) == False and file.split(".")[1] == "csv":
		shutil.move(f"/home/husain/Public/Data_Project/Pandas-Data-Science-Tasks/{file}", f"/home/husain/Public/Data_Project/Pandas-Data-Science-Tasks/sales_data/{file}")
		continue