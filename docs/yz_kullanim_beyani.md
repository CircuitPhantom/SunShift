# YZ Kullanım Beyanı

| Araç | Aşama | Amaç |
|---|---|---|
| Google Gemini | Faz 1 | Fikir araştırması, problem cümlesi, kullanıcı hikâyesi taslakları, veri kaynağı araştırması |
| Claude Code (Claude Sonnet 5.5, Anthropic) | Faz 1–2 | Kural ve veri inceleme, veri indirme, analiz, kod, test, grafik, belge ve sunum taslakları |
| Claude Code (Claude Opus 5.5, Anthropic) | Faz 2b | Kod incelemesi ve düzeltmeler, "batarya kurulmazsa" senaryosu (CO₂e ve enerji kaybı), arayüz tasarımı, grafikler, güncel veri ve model araştırması (web araması), tahmin modelinin kodu ve sınanması, belge güncellemesi |
| Hackathon MCP sunucusu (Claude Code içinden) | Faz 1, Faz 2b | Kural, faz, değerlendirme ve teslim bilgisi okuma |

Kodun ve belge taslaklarının büyük bölümü yapay zekâ tarafından üretildi. Takım çıktıları testlerle, veriyle karşılaştırarak ve uygulamayı çalıştırarak kontrol etti; her önemli prompt ve doğrulaması [Prompt Book](prompt_book.md)'ta yazılıdır.

Takım, yapay zekâ aracına kişisel veri girmemiştir.

**Uygulamanın içindeki model:** Tahmin modeli (scikit-learn Ridge regresyon) bir yapay zekâ sohbet aracı değildir; uygulama açılırken takımın açık verisiyle bilgisayarda eğitilir. İnternete veri göndermez. Hazır modeller (Amazon Chronos-Bolt, Google TimesFM) araştırıldı ancak kısa ufuklu tahmin için tasarlandıkları ve büyük bağımlılık (PyTorch) gerektirdikleri için seçilmedi.
