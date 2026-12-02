import cv2


def main():
    # Örnek görseli yükle
    goruntu = cv2.imread("goruntu.jpg")

    if goruntu is None:
        raise FileNotFoundError(
            "goruntu.jpg bulunamadı. Depoya bir görsel ekleyin veya dosya yolunu değiştirin."
        )

    # Gri tonlamaya çevir
    gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)

    # Yeniden boyutlandır
    yeniden_boyutlandırılmış = cv2.resize(gri, (500, 500))

    # Bulanıklaştır
    bulanık = cv2.GaussianBlur(yeniden_boyutlandırılmış, (5, 5), 0)

    # Kenarları bul
    kenarlar = cv2.Canny(bulanık, 100, 200)

    # Sonuçları kaydet
    cv2.imwrite("gri.jpg", yeniden_boyutlandırılmış)
    cv2.imwrite("bulanık.jpg", bulanık)
    cv2.imwrite("kenarlar.jpg", kenarlar)

    print("İşlem tamamlandı: gri.jpg, bulanık.jpg, kenarlar.jpg")


if __name__ == "__main__":
    main()
