using Microsoft.EntityFrameworkCore;
var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddControllersWithViews();
builder.Services.AddDbContext<MiniLibrarySystem.Data.LibraryDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));

var app = builder.Build();

// Configure the HTTP request pipeline.
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseRouting();

app.UseAuthorization();

app.MapStaticAssets();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

using (var scope = app.Services.CreateScope())
{
    var services = scope.ServiceProvider;
    var context = services.GetRequiredService<MiniLibrarySystem.Data.LibraryDbContext>();
    
    // Tự động tạo database nếu chưa có
    context.Database.EnsureCreated();

    // Nếu bảng Books đang trống, thêm vài cuốn sách mẫu
    if (!context.Books.Any())
    {
        context.Books.AddRange(
            new MiniLibrarySystem.Models.Book { Title = "Lập trình C#", Author = "Tạ Ánh My", Quantity = 10 },
            new MiniLibrarySystem.Models.Book { Title = "Cấu trúc dữ liệu", Author = "Anh Thư", Quantity = 5 }
        );
        context.SaveChanges();
    }
}

app.Run();
