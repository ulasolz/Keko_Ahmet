# Keko Ahmet İnşaat

Proje kaynakları `src/KekoAhmetInsaat/` klasöründeki ASP.NET Core MVC uygulamasından çıkarılmıştır. Derleme çıktıları ve ZIP arşivi kaynak depoda tutulmaz.

GitHub Pages'te çalışabilmesi için `site/` altında aynı sayfaların statik sürümü bulunur. `main` dalına gönderilen değişiklikler GitHub Actions ile otomatik yayımlanır.

Beklenen yayın adresi (GitHub Pages etkinleştirildiğinde): https://ulasolz.github.io/Keko_Ahmet/

## Yerelde çalıştırma

ASP.NET Core uygulamasını çalıştırmak için:

```bash
dotnet run --project src/KekoAhmetInsaat
```

Statik siteyi yerelde önizlemek için `site/` klasörünü bir statik HTTP sunucusuyla sunun.
