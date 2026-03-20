# Readme
1. 安装环境
conda create -n MAENet python=3.10 -y
conda activate MAENet
pip install -r requirements.txt


2. 测试Gopro数据集
python -m basicsr.test -opt options/test/GoPro/test_MAENet_GoPro.yml
PSNR: 34.5023         # SSIM: 0.9697


3. 测试REBlur数据集
(1) 将REBlur数据集(Raw)处理为DA事件表示
python /home/zy/data/zy/zhaoyue/DA_event_deblur-main/scripts/data_preparation/make_voxels_real.py --input_path /home/zy/data/zy/zhaoyue/Datasets/REBlur_rawevents/train/ --save_path /home/zy/data/zy/zhaoyue/Datasets/MAENet_REBlur/train/ --voxel_method ASYNAV_real_data

python -m basicsr.test -opt options/test/REBlur/test_MAENet_REBlur.yml
