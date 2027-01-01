using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using KekoAhmetInsaat.Models;

namespace KekoAhmetInsaat.Controllers;

public class HomeController : Controller
{
    public IActionResult Index()
    {
        ViewData["Title"] = "Ana Sayfa";
        return View();
    }

    public IActionResult Urunler()
    {
        ViewData["Title"] = "Ürünler";
        return View();
    }

    public IActionResult Hakkimizda()
    {
        ViewData["Title"] = "Hakkımızda";
        return View();
    }

    public IActionResult Iletisim()
    {
        ViewData["Title"] = "İletişim";
        return View();
    }

    public IActionResult Referanslar()
    {
        ViewData["Title"] = "Referanslar";
        return View();
    }

    [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
    public IActionResult Error()
    {
        return View(new ErrorViewModel { RequestId = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
    }
}
