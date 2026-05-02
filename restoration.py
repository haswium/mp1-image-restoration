import cv2
import numpy as np
from matplotlib import pyplot as plt
import os

def MenghitungHistogram(img):
    Histogram = np.zeros(256,dtype=np.int32)
    for i in range(0, img.shape[0]):
        for j in range(0, img.shape[1]):
            r = img[i, j]
            Histogram[r] += 1
    return Histogram

def MedianFilterManual(image, size=3):
    pad = size // 2
    padded_img = np.pad(image, pad, mode="edge")
    output = np.zeros_like(image, dtype=np.uint8)
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            window = padded_img[i : i + size, j : j + size]
            output[i, j] = int(np.median(window))
    return output

def GaussianFilterManual(image):
    kernel = np.array([[1,  4,  7,  4, 1],
                       [4, 16, 26, 16, 4],
                       [7, 26, 41, 26, 7],
                       [4, 16, 26, 16, 4],
                       [1,  4,  7,  4, 1]]) / 273
    pad = 2
    padded_img = np.pad(image, pad, mode="edge")
    output = np.zeros_like(image, dtype=np.float32)
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            region = padded_img[i : i + 5, j : j + 5]
            output[i, j] = np.sum(region * kernel)
    return np.clip(output, 0, 255).astype(np.uint8)

def ContrastStretching(img):
    p_min = np.min(img)
    p_max = np.max(img)
    img_out = (img - p_min) * (255.0 / (p_max - p_min + 1e-5))
    return np.clip(img_out, 0, 255).astype(np.uint8)

def SharpeningManual(img, intensity=0.5):
    kernel = np.array([[0, -1, 0], [-1, 4, -1], [0, -1, 0]])
    pad = 1
    padded_img = np.pad(img, pad, mode="edge")
    edges = np.zeros_like(img, dtype=np.float32)
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            region = padded_img[i : i + 3, j : j + 3]
            edges[i, j] = np.sum(region * kernel)
    output = img.astype(np.float32) + (intensity * edges)
    return np.clip(output, 0, 255).astype(np.uint8)

base_dir = os.path.dirname(__file__)

input_path = os.path.join(base_dir, "input", "lena_noisy.png")
output_path = os.path.join(base_dir, "output", "lena_restored.png")

img = cv2.imread(input_path)

b_awal, g_awal, r_awal = cv2.split(img)
h_b_awal = MenghitungHistogram(b_awal)
h_g_awal = MenghitungHistogram(g_awal)
h_r_awal = MenghitungHistogram(r_awal)

processed_channels = []

for channel in [b_awal, g_awal, r_awal]:
    ch_median = MedianFilterManual(channel, 7)
    ch_median1 = MedianFilterManual(ch_median, 5)
    ch_gaussian = GaussianFilterManual(ch_median1)
    ch_stretch = ContrastStretching(ch_gaussian)
    ch_median2 = MedianFilterManual(ch_stretch, 3)
    ch_sharp = SharpeningManual(ch_median2, intensity=0.6)
    processed_channels.append(ch_sharp)

img_final = cv2.merge((processed_channels[0], processed_channels[1], processed_channels[2]))

cv2.imwrite(output_path, img_final)

b_akhir, g_akhir, r_akhir = cv2.split(img_final)
h_b_akhir = MenghitungHistogram(b_akhir)
h_g_akhir = MenghitungHistogram(g_akhir)
h_r_akhir = MenghitungHistogram(r_akhir)

plt.figure(figsize=(15, 8))

plt.subplot(1, 2, 1)
plt.title("Histogram Citra Rusak (B, G, R)")
plt.plot(h_b_awal, color="blue", label="Blue")
plt.plot(h_g_awal, color="green", label="Green")
plt.plot(h_r_awal, color="red", label="Red")
plt.legend()
plt.xlim([0, 255])
plt.grid(alpha=0.3)

plt.subplot(1, 2, 2)
plt.title("Histogram Citra Hasil (B, G, R)")
plt.plot(h_b_akhir, color="blue", label="Blue")
plt.plot(h_g_akhir, color="green", label="Green")
plt.plot(h_r_akhir, color="red", label="Red")
plt.legend()
plt.xlim([0, 255])
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

cv2.imshow("Citra Rusak", img)
cv2.imshow("Citra Hasil", img_final)

cv2.waitKey(0)
cv2.destroyAllWindows()
