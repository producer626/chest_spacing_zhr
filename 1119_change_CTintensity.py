import os
import nibabel as nib
import numpy as np

# 输入和输出文件夹路径
input_folder = "/media/user_gou/1c618aae-7fec-430d-8c2e-05c8b44404ed/zhr_data/test_reference_20250205"  # 替换为包含 CT 文件的文件夹路径
output_folder = "/media/user_gou/新加卷/whole_body_segmentator/whole_body_seg/DATA/nnUNet_raw/Dataset105_TotalSegmentator_wholebody/test_reference_20250205"  # 替换为保存调整后文件的文件夹路径

# 创建输出文件夹（如果不存在）
os.makedirs(output_folder, exist_ok=True)

# 设置目标强度范围 [-1000, 1300]
target_min = -1000
target_max = 1500

# 遍历输入文件夹中的所有 NIfTI 文件
for file_name in os.listdir(input_folder):
    if file_name.endswith(".nii") or file_name.endswith(".nii.gz"):  # 只处理 NIfTI 文件
        input_path = os.path.join(input_folder, file_name)
        output_path = os.path.join(output_folder, file_name)

        # 读取 NIfTI 文件
        nii_image = nib.load(input_path)
        image_data = nii_image.get_fdata()

        # 获取当前强度范围
        min_intensity = np.min(image_data)
        max_intensity = np.max(image_data)

        # 线性映射到目标范围
        rescaled_data = target_min + (image_data - min_intensity) * (target_max - target_min) / (
                    max_intensity - min_intensity)
        # 将映射后的值转换为整数
        rescaled_data = np.round(rescaled_data).astype(int)  # 四舍五入并转为整数类型

        # 创建新的 NIfTI 图像
        rescaled_nii_image = nib.Nifti1Image(rescaled_data, affine=nii_image.affine, header=nii_image.header)
        rescaled_nii_image.header.set_data_dtype(np.int32)
        # 保存调整后的文件
        nib.save(rescaled_nii_image, output_path)
        print(f"文件 {file_name} 已处理并保存到 {output_path}")

print("所有文件已处理完成！")
