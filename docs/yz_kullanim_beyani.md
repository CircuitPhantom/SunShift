<img src="../assets/logo.png" alt="SunShift" width="220">

# YZ Kullanım Beyanı

| Araç | Amaç |
|---|---|
| Google Gemini | Fikir araştırması, problem cümlesi, kullanıcı hikâyesi taslakları, veri kaynağı araştırması |
| Claude Code (Claude Sonnet 5.5, Anthropic) | Kural ve veri inceleme, veri indirme, analiz, kod, test, grafik, belge ve sunum taslakları |
| Claude Code (Claude Opus 5.5, Anthropic) | Kod incelemesi ve düzeltmeler, "batarya kurulmazsa" senaryosu (CO₂e ve enerji kaybı), arayüz tasarımı, grafikler, güncel veri ve model araştırması (web araması), tahmin modelinin kodu ve sınanması, batarya modeli önerisi, GitHub Pages (stlite) sürümü, logonun uygulamaya eklenmesi, belge güncellemesi |
| ChatGPT (OpenAI) | Logo tasarımı (görsel üretimi); yarışma sunumunun (PowerPoint ve PDF) hazırlanması ve güncellenmesi |
| Hackathon MCP sunucusu (Claude Code içinden) | Kural, faz, değerlendirme ve teslim bilgisi okuma |


Kodun ve belge taslaklarının büyük bölümü yapay zekâ tarafından üretildi. Takım çıktıları testlerle, veriyle karşılaştırarak ve uygulamayı çalıştırarak kontrol etti; her önemli prompt ve doğrulaması [Prompt Book](prompt_book.md)'ta yazılıdır.

Takım, yapay zekâ aracına kişisel veri girmemiştir.

**Uygulamanın içindeki model:** Tahmin modeli (scikit-learn Ridge regresyon) bir yapay zekâ sohbet aracı değildir; uygulama açılırken takımın açık verisiyle bilgisayarda eğitilir. İnternete veri göndermez. Hazır modeller (Amazon Chronos-Bolt, Google TimesFM) araştırıldı ancak kısa ufuklu tahmin için tasarlandıkları ve büyük bağımlılık (PyTorch) gerektirdikleri için seçilmedi.
