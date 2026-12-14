from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Variabel Python di memori untuk menyimpan judul halaman utama
judul_halaman = "Personal Profile"


def akses_lokal_saja() -> bool:
    return request.remote_addr in ("127.0.0.1", "::1")


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", judul_halaman=judul_halaman)


@app.route("/lab/update", methods=["POST"])
def update_judul():
    global judul_halaman

    if not akses_lokal_saja():
        return "Akses ditolak: hanya tersedia dari lokal.", 403

    judul_baru = request.form.get("judul_halaman", "").strip()
    if judul_baru:
        judul_halaman = judul_baru

    return redirect(url_for("index"))


if __name__ == "__main__":
    # Pastikan bind ke 127.0.0.1 agar tidak terekspos ke jaringan luar
    app.run(host="127.0.0.1", port=5000, debug=True)