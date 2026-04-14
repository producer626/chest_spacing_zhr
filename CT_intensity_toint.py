import os

import numpy as np
import nibabel as nib


files = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/4D_Lung_nii_img"
output_path = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/4D_Lung_nii_img_toint"
if not os.path.exists(output_path):
    os.makedirs(output_path)
for file in os.listdir(files):
    filepath = os.path.join(files, file)
    # 加载图像
    img = nib.load(filepath)
    data = img.get_fdata()  # 获取浮点数据

    # 将强度值四舍五入并转换为整数类型
    data_int = np.rint(data).astype(np.int32)

    # 创建新图像，指定数据类型为int32，并使用新的头文件
    new_img = nib.Nifti1Image(data_int, img.affine)
    new_img.header.set_data_dtype(np.int32)  # 确保数据格式为整数型

    # 保存为新图像文件
    # img_int = nib.Nifti1Image(data_int, img.affine, img.header)
    nib.save(new_img, os.path.join(output_path, file))

