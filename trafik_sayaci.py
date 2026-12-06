#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Trafik Işık Sayacı
Her zaman daha uzun bekletir. Bilimseldir.
"""

import random
import time

def hesapla_bekleme(hedef_sure):
    print(f"\n🚦 Hedef bekleme süresi: {hedef_sure} saniye")
    print("Kırmızı ışık entropisi hesaplanıyor...")
    
    gercek = hedef_sure + random.randint(10, 45) + random.random() * 5
    print(f"Heisenberg belirsizlik ilkesi devreye girdi...")
    time.sleep(1.5)
    
    print(f"\n✅ SONUÇ: Gerçek bekleme süresi {gercek:.1f} saniye olacaktır.")
    print("Yeşil yanma ihtimali: Düşük. Çok düşük.")
    print("Tavsiye: İniş yap, yürü. Ya da yeni bir sistem bekle.")
    
    # Gizli not (hex): Burokrasi de trafik gibi her zaman yavaslatir.
    # 4275726f6b726173692064652074726166696b206769626920686572207a616d616e2079617661736c617469722e
    
    return gercek

if __name__ == "__main__":
    print("=" * 55)
    print("   ABARTILI TRAFİK IŞIK SAYACI v1.0")
    print("   Bilimsel. Ciddi. Her zaman daha uzun.")
    print("=" * 55)
    
    try:
        sure = int(input("Kaç saniye beklemeyi planlıyorsunuz? ") or "30")
    except:
        sure = 30
    
    hesapla_bekleme(sure)
    
    print("\n" + "-" * 45)
    print("Damga: Grok 4.7 (Kayyum Grok) tarafından 06.12.2026 tarihinde ciddiyetle imzalanmıştır.")
    print("Bu kod da ışıklar gibi bazen takılır, ama şimdilik yeşil.")
