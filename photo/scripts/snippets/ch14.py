# 一、拍星星：快門太長，星星會拖成線
def rule_500(focal, crop=1.0):
    return 500 / (focal * crop)

def npf(focal, aperture, pixel_pitch_um):
    """比較嚴格的估算：把光圈和像素大小也算進去"""
    return (35 * aperture + 30 * pixel_pitch_um) / focal

print("星星不拖線的最長快門（全片幅、每個像素約 6 微米）：")
for focal in (14, 24, 35, 50):
    print(f"  {focal}mm f/2.8：500 法則 {rule_500(focal):4.1f} 秒，嚴格的估算 {npf(focal, 2.8, 6):4.1f} 秒")

# 二、夜景的曝光：光少了多少級
SCENES = [("晴天", 15), ("室內", 7), ("夜晚的街道", 5), ("遠處的城市夜景", 2), ("滿月下的風景", -2), ("銀河", -7)]
print("和晴天比，每種場景少了幾級光（每一級是一半）：")
for name, scene_ev in SCENES:
    stops = 15 - scene_ev
    print(f"  {name:10} 少 {stops:2} 級，也就是 {2 ** stops:>10,} 分之一")

# 三、銀河的典型設定是怎麼來的
import math
def shutter(scene_ev, aperture, iso):
    return aperture ** 2 / 2 ** (scene_ev + math.log2(iso / 100))
for aperture, iso in ((2.8, 3200), (1.8, 3200), (4, 6400)):
    print(f"  銀河（EV -7）、f/{aperture}、ISO {iso}：需要約 {shutter(-7, aperture, iso):.0f} 秒")

# 四、車軌和絲絹般的水：時間越長，動的東西畫出的線越長
for seconds in (1, 8, 30):
    print(f"  快門 {seconds:2} 秒：時速 40 公里的車開過 {40 / 3.6 * seconds:.0f} 公尺")

# 五、高感光度的代價：每高一級，進來的光少一半，雜訊相對明顯
for iso in (100, 800, 6400, 25600):
    light = 100 / iso
    print(f"  ISO {iso:>5}：感光元件實際收到的光是 ISO 100 的 {light:.1%}")
