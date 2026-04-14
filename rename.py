import os

# 指定文件夹路径
folder_path = '/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/chest_seg_tumor_finetuning_zhr/data/nii_data_0000'

# 遍历文件夹中的每个文件
for filename in os.listdir(folder_path):
    # 检查文件是否以".nii.gz"结尾
    if filename.endswith(".nii.gz"):
        # 构造新的文件名
        new_filename = filename.replace(".nii.gz", "_0000.nii.gz")
        # 获取完整路径
        old_filepath = os.path.join(folder_path, filename)
        new_filepath = os.path.join(folder_path, new_filename)
        # 重命名文件
        os.rename(old_filepath, new_filepath)

print("文件名已成功修改。")
