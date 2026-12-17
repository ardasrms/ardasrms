# TruthLens AI


Türkçe ve İngilizce haber dili inceleme prototipi. Risk modelinin, bir iddianın kaynağıyla uyuşup uyuşmadığına ilişkin karardan ayrı tutulduğu bir editör çalışma alanı. Sonuçlar yayın kararı vermek için yeterli değildir.

## Çalıştır
1. ZIP dosyasını çıkar. Windows 11'de 64 bit Python 3.12 ve py launcher ile install.bat, ardından start.bat çalıştır. Linux için bash start.sh kullan.
2. http://127.0.0.1:8000 adresinde deneme hesabı oluştur. /docs etkileşimli API belgesidir. Örnek yükle ile ilk analizi yap. Sonuçtaki kaynak bağlantısını aç.
3. İsteğe bağlı .env ayarlarını .env.example üzerinden kur. JWT_SECRET boşsa yeniden başlatma oturumu kapatır. ADMIN_EMAIL atamadan önce yerel hesabı sen oluştur. E-posta sahipliği doğrulanmaz.
4. Çevrimdışı deneme için frontend/TruthLens_AI_Demo.html aç. İki eğitimli LR modelini içerir. SVM ile aynı sonuç beklenmez. Kanıt, sohbet, URL ve üyelik için sunucu gerekir.

## Komut satırı
Proje kökünde Python 3.12 sanal ortamı kullan. Araştırma kurulumu büyük paketler indirir. Yalnız temel ürün için ilk üç komut yeterlidir.

    python -m pip install -r requirements.txt
    python -m pytest -q
    python -m uvicorn backend.app:app

## Deneyleri tekrarla
Önce docs/technical/Data.md dosyasını incele. Veri kümesi sürümü değişirse reports/checksums.txt ile farkı araştır. Eğitim modellerin üzerine yazar. Ayrı kopyada çalıştır ve sonrasında sunucuyu yeniden başlat.

    python -m pip install -r research.txt
    python scripts/download.py
    python -m src.preprocessing.data tr
    python -m src.preprocessing.data en
    python -m src.preprocessing.data liar
    python -m src.training.train tr
    python -m src.training.train en
    python -m src.training.train liar
    python deep.py tr lstm
    python deep.py liar lstm
    python deep.py tr bert
    python deep.py liar bert
    python scripts/source_test.py
    python scripts/eda.py
    python -m src.explainability.explain
    python scripts/demo.py
    streamlit run dashboard/streamlit_app.py

Notebookları 01, 03 ve 02 sırasıyla başlat. Colab'de proje klasörünü /content altına çıkar ve research.txt kur. Ortamın Python sürümü bağımlılıkları etkileyebilir. spaCy İngilizce yardımcı analizi için python -m spacy download en_core_web_sm kullan. Bu yardımcı yöntem üretim ön işlemesinden ayrıdır. LSTM ve BERT sınıflarını yüklemek için proje kökünden joblib.load ile uygun models dosyasını aç. predict_proba fonksiyonuna bir metin listesi ver. BERT için ilk çağrı Hugging Face ağırlıklarını indirir. WEIGHTS istenirse model kimliği dizinlerini içeren yerel üst klasörü gösterebilir.

## Deney sonuçları
|Deney|Eğitim / doğrulama / test|Servis|Test makro F1|
|---|---|---|---|
|Türkçe|3527 / 882 / 882|SVM|0,9164|
|WELFake|41433 / 10360 / 10360|SVM|0,9035|
|LIAR|5377 / 1344 / 1345|LR|0,6264|

Teyit alt grubunda makro F1 0,559. WELFake etiket yönü tartışmalıdır. Türkçe ve İngilizce sonuçlarını birleştirme. Sonuç Excel'i sabit bir deney anlık görüntüsüdür. reports dizinindeki npz dosyaları test hedefleri ve skorları, JSON kayıtları sınıf raporu ve karışıklık matrislerini içerir. models/registry.json ilk dağıtımın SHA-256 manifestidir. Sadece güvenilen joblib dosyalarını yükle.

## Genişletmeler
EMBED değişkenine sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 veya yerel klasör yolu verildiğinde araştırma paketleriyle FAISS araması açılır. LLM_URL tam OpenAI uyumlu chat/completions adresi, LLM_MODEL model adı ve LLM_KEY isteğe bağlı gizli değerdir. Etkinse yalnız soru niyet sınıflandırıcısına gönderilir. Temel kullanımda tümü boş kalır. Bilgi kartları otomatik güncellenmez. Veritabanı, Docker ve SQL ayrıntıları deployment/README.md ve database altında. Drift örneği için kayıt başına bir skor içeren recent.txt ile python scripts/drift.py reports/trSVM.npz recent.txt çalıştır.

## Kalite ve portföy
reports altında test raporu, docs altında iş analizi ve diyagramlar, presentation altında sunum bulunur. Test kullanıcısıyla temiz bir sunucu başlatarak CHROME değişkenine Chromium çalıştırılabilir dosyasını ver ve python tests/browser.py çalıştır. Bu işlem assets ekran görüntülerini yeniler. CI şablonu derleme ve etiketli imaj arşivi üretir. Canlı dağıtım yapmaz. Kullanıcı kayıtları ve .env repoya eklenmemeli.
