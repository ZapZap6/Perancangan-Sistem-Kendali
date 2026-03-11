Aplikasi Sistem Kendali adalah aplikasi desktop berbasis Python yang dirancang untuk membantu analisis sistem orde 1, orde 2, dan orde 3. Aplikasi ini dibuat menggunakan Tkinter sebagai antarmuka utama dan dilengkapi dengan fitur analisis dasar sistem kendali, visualisasi grafik, serta pengujian stabilitas sistem.

Melalui aplikasi ini, pengguna dapat memasukkan koefisien persamaan diferensial untuk sistem orde 1, orde 2, maupun orde 3. Setelah data dimasukkan, aplikasi akan menghitung berbagai parameter penting seperti fungsi alih G(s), gain K, konstanta waktu tau untuk sistem orde 1, frekuensi alami wn dan rasio redaman zeta untuk sistem orde 2, jenis respons sistem, letak pole, pole dominan, dan stabilitas sistem.

Selain analisis dasar, aplikasi ini juga menyediakan fitur visualisasi dalam bentuk Bode Plot, Nyquist Plot, dan Root Locus. Ketiga grafik ini membantu pengguna memahami karakteristik frekuensi dan perilaku sistem kendali secara lebih jelas. Aplikasi juga dilengkapi dengan metode Kriteria Routh-Hurwitz untuk menganalisis stabilitas sistem berdasarkan koefisien penyebut fungsi alih.

Bentuk persamaan yang saat ini didukung adalah:
- orde 1: a1*y'(t) + a0*y(t) = b0*x(t)
- orde 2: a2*y''(t) + a1*y'(t) + a0*y(t) = b0*x(t)
- orde 3: a3*y'''(t) + a2*y''(t) + a1*y'(t) + a0*y(t) = b0*x(t)

Aplikasi ini dibangun menggunakan Python dengan bantuan beberapa library seperti NumPy, SciPy, Matplotlib, Pillow, dan Tkinter. Untuk kebutuhan distribusi, aplikasi juga dapat dikemas menjadi file .exe menggunakan PyInstaller sehingga bisa dijalankan langsung di Windows tanpa harus membuka file Python secara manual.

Struktur utama proyek terdiri dari file main.py sebagai file utama untuk menjalankan aplikasi, gui.py untuk antarmuka, core_system.py untuk logika analisis sistem, plots.py untuk pembuatan grafik, routh_utils.py untuk perhitungan tabel Routh-Hurwitz, serta folder pictures untuk menyimpan gambar profil developer.

Sebagai contoh pengujian, aplikasi ini telah digunakan untuk menganalisis beberapa sistem, seperti:
- sistem orde 1: 2y'(t) + y(t) = 4x(t)
- sistem orde 2: y''(t) + 4y'(t) + 25y(t) = 25x(t)
- sistem orde 3: y'''(t) + 4y''(t) + 5y'(t) + 2y(t) = x(t)

Dari pengujian tersebut, aplikasi berhasil menampilkan fungsi alih, nilai parameter sistem, pole, stabilitas, serta grafik-grafik pendukung sesuai teori sistem kendali.

Saat ini aplikasi masih menggunakan pembilang sederhana berupa konstanta b0, sehingga belum mendukung analisis zero umum maupun deteksi minimum phase dan non-minimum phase. Pengembangan selanjutnya dapat diarahkan pada penambahan input pembilang umum, perhitungan zero, deteksi minimum phase dan non-minimum phase, serta penyempurnaan tampilan dan packaging aplikasi.

Aplikasi ini dikembangkan oleh Muhamad Zhalfa Aulia Gammaila, mahasiswa D4 Teknik Elektronik Politeknik Negeri Bandung, angkatan 2024. Proyek ini dibuat untuk mendukung pembelajaran, praktikum, dan pengembangan aplikasi analisis sistem kendali berbasis Python.
