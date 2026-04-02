import socket
import tkinter as tk
from tkinter import filedialog
results_list = []
services = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP"
}

def scan_ports():
    target = ip_entry.get()
    start_port = int(start_entry.get())
    end_port = int(end_entry.get())

    result_text.delete("1.0", tk.END)

    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            service = services.get(port, "Bilinmeyen servis")
            line = f"Port {port} AÇIK\n"
            result_text.insert(tk.END, line)
            results_list.append(line)
        sock.close()


window = tk.Tk()
window.title("Port Scanner")
window.geometry("500x400")

title = tk.Label(window, text="Port Scanner Tool", font=("Arial", 16))
title.pack(pady=10)

ip_entry = tk.Entry(window, width=30)
ip_entry.pack(pady=5)
ip_entry.insert(0, "scanme.nmap.org")

start_entry = tk.Entry(window, width=10)
start_entry.pack(pady=5)
start_entry.insert(0, "20")

end_entry = tk.Entry(window, width=10)
end_entry.pack(pady=5)
end_entry.insert(0, "100")

import threading
def save_results():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text files", "*.txt")])
    if file_path:
        with open(file_path, "w") as f:
            for line in results_list:
                f.write(line)
scan_button = tk.Button(window, text="Scan", command=lambda: threading.Thread(target=scan_ports).start())
scan_button.pack(pady=10)
save_button = tk.Button(window, text="Sonuçları Kaydet", command=save_results)
save_button.pack(pady=5)
result_text = tk.Text(window, height=15, width=50)
result_text.pack(pady=10)

window.mainloop()