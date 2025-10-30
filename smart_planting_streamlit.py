"""
Smart Planting Project - Streamlit Web App
Aplikasi untuk membantu menanam tanaman dengan panduan lengkap
Tanpa Database - Semua data disimpan di session state
"""

import streamlit as st
import pandas as pd
from datetime import datetime

# Konfigurasi halaman
st.set_page_config(
    page_title="Smart Planting Project",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS Custom untuk tampilan modern
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=Roboto:wght@400;500;700&display=swap');
    
    .stApp {
        font-family: 'Roboto', sans-serif;
    }
    
    h1, h2, h3 {
        font-family: 'Poppins', sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #2d6a4f 0%, #1b4332 100%);
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .main-title {
        color: white;
        font-size: 36px;
        font-weight: 700;
        margin: 0;
        font-family: 'Poppins', sans-serif;
    }
    
    .main-subtitle {
        color: #95d5b2;
        font-size: 16px;
        margin: 5px 0 0 0;
    }
    
    .info-card {
        padding: 20px;
        border-radius: 12px;
        margin: 15px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .info-card-perawatan {
        background: linear-gradient(135deg, #95d5b2 0%, #74c69d 100%);
        border-left: 5px solid #2d6a4f;
    }
    
    .info-card-hama {
        background: linear-gradient(135deg, #ffd166 0%, #ffb703 100%);
        border-left: 5px solid #fb8500;
    }
    
    .info-card-hindari {
        background: linear-gradient(135deg, #ef476f 0%, #d62828 100%);
        border-left: 5px solid #9d0208;
    }
    
    .info-title {
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 10px;
        font-family: 'Poppins', sans-serif;
    }
    
    .info-text {
        font-size: 14px;
        line-height: 1.6;
        color: #212529;
    }
    
    .task-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        margin: 12px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.08);
        border-left: 5px solid #2d6a4f;
    }
    
    .task-card-done {
        background: linear-gradient(135deg, #52b788 0%, #40916c 100%);
        border-left: 5px solid #1b4332;
    }
    
    .task-name {
        font-size: 16px;
        font-weight: 700;
        color: #212529;
        margin-bottom: 5px;
    }
    
    .task-name-done {
        color: white;
        text-decoration: line-through;
    }
    
    .task-time {
        font-size: 14px;
        color: #6c757d;
    }
    
    .task-time-done {
        color: rgba(255,255,255,0.9);
    }
    
    .tips-box {
        background: linear-gradient(135deg, #52b788 0%, #2d6a4f 100%);
        padding: 20px;
        border-radius: 12px;
        margin-top: 20px;
        text-align: center;
    }
    
    .tips-text {
        color: white;
        font-size: 14px;
        line-height: 1.6;
        margin: 0;
    }
    
    .notification-box {
        background: linear-gradient(135deg, #ef476f 0%, #d62828 100%);
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 20px;
        box-shadow: 0 4px 8px rgba(239, 71, 111, 0.3);
    }
    
    .notification-text {
        color: white;
        font-size: 16px;
        font-weight: 600;
        text-align: center;
        margin: 0;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Data tanaman lengkap - PERBAIKAN: Semua string dikutip dengan benar
PLANT_DATA = {
    'Dataran Rendah': {
        'Buah-buahan': {
            'Pisang': {
                'perawatan': 'Siram secara teratur 2x sehari. Berikan pupuk organik setiap 2 minggu. Pastikan drainase baik.',
                'hama': 'Hindari kumbang penggerek batang dengan menjaga kebersihan area tanam. Semprot dengan pestisida alami jika perlu.',
                'hindari': 'Jangan menanam di area yang tergenang air. Hindari pemupukan berlebihan yang dapat merusak akar.'
            },
            'Mangga': {
                'perawatan': 'Siram saat musim kemarau. Pangkas cabang yang tidak produktif. Beri pupuk NPK saat berbunga.',
                'hama': 'Waspadai lalat buah. Bungkus buah muda dengan plastik. Gunakan perangkap feromon.',
                'hindari': 'Hindari penyiraman berlebihan saat berbunga. Jangan menanam terlalu rapat.'
            },
            'Jeruk': {
                'perawatan': 'Siram teratur hindari kekeringan. Pemangkasan ringan untuk sirkulasi udara. Pupuk setiap 3 bulan.',
                'hama': 'Kutu daun bisa menyerang. Semprot dengan air sabun atau pestisida organik.',
                'hindari': 'Jangan biarkan air menggenang di sekitar batang. Hindari luka pada batang.'
            },
            'Jambu Air': {
                'perawatan': 'Siram 2x sehari saat musim kering. Berikan pupuk kandang setiap bulan. Pangkas tunas air.',
                'hama': 'Lalat buah adalah musuh utama. Gunakan perangkap atau bungkus buah.',
                'hindari': 'Hindari tanah yang terlalu asam. Jangan terlalu banyak memangkas saat berbuah.'
            },
            'Pepaya': {
                'perawatan': 'Siram rutin 2x sehari. Beri pupuk NPK setiap bulan. Pangkas daun tua dan kuning.',
                'hama': 'Tungau dan kutu daun. Semprot dengan air keras atau pestisida organik.',
                'hindari': 'Hindari genangan air yang dapat menyebabkan busuk akar. Jangan menanam terlalu rapat.'
            }
        },
        'Sayuran': {
            'Kangkung': {
                'perawatan': 'Siram 2x sehari pagi dan sore. Beri pupuk organik cair seminggu sekali. Panen setelah 25-30 hari.',
                'hama': 'Ulat dan kutu daun. Semprot dengan pestisida nabati atau air bawang putih.',
                'hindari': 'Jangan biarkan tanah kering. Hindari penyiraman berlebihan yang menyebabkan busuk.'
            },
            'Bayam': {
                'perawatan': 'Siram teratur jaga kelembaban tanah. Beri pupuk kompos saat tanam. Panen 30-40 hari.',
                'hama': 'Ulat grayak. Ambil manual atau semprot pestisida organik.',
                'hindari': 'Hindari panas terik berlebihan. Jangan menanam terlalu rapat.'
            },
            'Sawi': {
                'perawatan': 'Siram pagi dan sore. Pemupukan susulan setiap 2 minggu. Panen umur 40-50 hari.',
                'hama': 'Ulat tritip. Gunakan jaring pelindung atau pestisida nabati.',
                'hindari': 'Hindari tanah yang terlalu asam. Jangan menyiram saat terik matahari.'
            },
            'Cabai': {
                'perawatan': 'Siram teratur hindari kekeringan. Beri ajir untuk penyangga. Pupuk NPK dan pupuk kandang bergantian.',
                'hama': 'Kutu daun trips dan lalat putih. Semprot pestisida nabati atau perangkap kuning.',
                'hindari': 'Hindari genangan air. Jangan memetik buah dengan cara menarik.'
            },
            'Terong': {
                'perawatan': 'Siram 2x sehari. Pasang ajir untuk penyangga. Pemupukan setiap 2 minggu dengan NPK.',
                'hama': 'Ulat penggerek buah. Bungkus buah muda atau semprot pestisida organik.',
                'hindari': 'Hindari pemangkasan berlebihan. Jangan menanam di tanah yang keras.'
            }
        },
        'Tanaman Hias': {
            'Anggrek': {
                'perawatan': 'Siram 2-3 kali seminggu dengan spray. Beri pupuk khusus anggrek sebulan sekali. Letakkan di tempat teduh.',
                'hama': 'Kutu sisik dan siput. Bersihkan manual atau semprot alkohol 70 persen.',
                'hindari': 'Hindari sinar matahari langsung. Jangan menyiram berlebihan yang menyebabkan busuk akar.'
            },
            'Mawar': {
                'perawatan': 'Siram pagi hari. Beri pupuk NPK dan kompos bergantian. Pangkas cabang mati dan bunga layu.',
                'hama': 'Kutu daun dan tungau. Semprot dengan pestisida organik.',
                'hindari': 'Hindari menyiram daun yang dapat menyebabkan jamur. Jangan membiarkan air menggenang.'
            },
            'Kembang Sepatu': {
                'perawatan': 'Siram rutin 1-2x sehari. Beri pupuk NPK setiap 2 minggu. Pangkas untuk merangsang bunga.',
                'hama': 'Kutu daun. Semprot dengan air sabun atau pestisida nabati.',
                'hindari': 'Hindari kekurangan air yang membuat bunga rontok. Jangan menanam di tempat teduh total.'
            }
        },
        'Tanaman Pangan': {
            'Padi': {
                'perawatan': 'Jaga level air sesuai fase pertumbuhan. Beri pupuk urea SP-36 dan KCl sesuai jadwal. Panen saat bulir menguning.',
                'hama': 'Wereng tikus dan burung. Gunakan pestisida nabati dan orang-orangan sawah.',
                'hindari': 'Hindari kekeringan saat fase berbunga. Jangan memanen terlalu dini atau terlambat.'
            },
            'Jagung': {
                'perawatan': 'Siram teratur terutama saat berbunga. Beri pupuk urea 3 kali dan NPK 2 kali. Bersihkan gulma.',
                'hama': 'Ulat tongkol. Teteskan minyak sayur ke rambut jagung atau semprot pestisida.',
                'hindari': 'Hindari kekeringan saat pembungaan. Jangan menanam terlalu rapat.'
            },
            'Singkong': {
                'perawatan': 'Siram saat awal tanam. Pembumbunan 2-3 bulan setelah tanam. Beri pupuk kandang dan NPK.',
                'hama': 'Kutu putih dan tungau. Semprot pestisida nabati atau potong bagian yang terserang.',
                'hindari': 'Hindari tanah yang tergenang. Jangan menanam stek yang terlalu tua.'
            }
        }
    },
    'Dataran Tinggi': {
        'Sayuran': {
            'Kentang': {
                'perawatan': 'Siram teratur jaga kelembaban. Pembumbunan 2x untuk pembentukan umbi. Pupuk NPK dan organik.',
                'hama': 'Ulat tanah dan penyakit busuk daun. Rotasi tanaman dan semprot fungisida nabati.',
                'hindari': 'Hindari genangan air. Jangan menanam di lahan bekas kentang tanpa rotasi.'
            },
            'Wortel': {
                'perawatan': 'Siram dengan spray agar benih tidak hanyut. Tanah harus gembur. Pupuk organik saat tanam.',
                'hama': 'Ulat tanah. Gunakan mulsa dan bersihkan lahan dengan baik.',
                'hindari': 'Hindari tanah berbatu yang membuat wortel bercabang. Jangan memberi pupuk kandang segar.'
            },
            'Brokoli': {
                'perawatan': 'Siram teratur. Beri pupuk NPK tinggi nitrogen untuk daun lalu tinggi fosfor untuk bunga. Mulsa untuk kelembaban.',
                'hama': 'Ulat tritip. Gunakan jaring pelindung atau pestisida nabati.',
                'hindari': 'Hindari suhu terlalu panas. Jangan memanen terlalu tua.'
            },
            'Kubis': {
                'perawatan': 'Siram teratur pagi dan sore. Beri pupuk kandang dan NPK. Jaga kebersihan lahan dari gulma.',
                'hama': 'Ulat kubis. Semprotkan pestisida nabati atau ambil manual.',
                'hindari': 'Hindari kekeringan yang membuat kubis tidak padat. Jangan menanam terlalu rapat.'
            }
        },
        'Buah-buahan': {
            'Stroberi': {
                'perawatan': 'Siram teratur jaga kelembaban. Mulsa dengan jerami. Beri pupuk NPK rendah nitrogen. Buang runner untuk buah lebih besar.',
                'hama': 'Siput dan burung. Gunakan perangkap siput dan jaring pelindung.',
                'hindari': 'Hindari genangan air yang menyebabkan busuk buah. Jangan menanam terlalu dalam.'
            },
            'Apel': {
                'perawatan': 'Siram saat musim kering. Pemangkasan untuk bentuk dan sirkulasi udara. Beri pupuk NPK setiap musim.',
                'hama': 'Ulat buah. Gunakan perangkap feromon atau semprot pestisida organik.',
                'hindari': 'Hindari pemangkasan saat musim dingin ekstrem. Jangan membiarkan buah bersentuhan dengan tanah.'
            },
            'Markisa': {
                'perawatan': 'Siram teratur pasang tali rambat. Beri pupuk NPK dan organik bergantian. Pangkas sulur tua.',
                'hama': 'Lalat buah dan kutu daun. Bungkus buah muda atau semprot pestisida nabati.',
                'hindari': 'Hindari genangan air. Jangan menanam di tempat terlalu teduh.'
            }
        },
        'Tanaman Hias': {
            'Lavender': {
                'perawatan': 'Siram saat tanah kering. Butuh sinar penuh. Pemangkasan setelah berbunga. Pupuk minimal.',
                'hama': 'Kutu daun kadang menyerang. Semprot air keras atau pestisida nabati.',
                'hindari': 'Hindari penyiraman berlebihan. Jangan menanam di tanah yang berat dan lembab.'
            },
            'Krisan': {
                'perawatan': 'Siram teratur. Beri pupuk NPK untuk bunga lebat. Pemangkasan tunas untuk bunga besar. Butuh sinar penuh.',
                'hama': 'Kutu daun dan trips. Semprot pestisida nabati.',
                'hindari': 'Hindari penyiraman daun yang menyebabkan jamur. Jangan membiarkan tanah terlalu kering.'
            },
            'Hydrangea': {
                'perawatan': 'Siram banyak butuh kelembaban tinggi. Beri pupuk seimbang. Warna bunga bisa diubah dengan pH tanah.',
                'hama': 'Kutu daun. Semprot air keras atau pestisida organik.',
                'hindari': 'Hindari kekeringan yang membuat bunga layu. Jangan memangkas terlalu banyak.'
            }
        },
        'Tanaman Perkebunan': {
            'Teh': {
                'perawatan': 'Siram teratur butuh kelembaban tinggi. Pemangkasan untuk merangsang tunas. Beri pupuk NPK setiap 3 bulan.',
                'hama': 'Kutu sisik dan trips. Semprot pestisida nabati atau minyak hortikultura.',
                'hindari': 'Hindari kekeringan yang mengurangi kualitas daun. Jangan memanen terlalu tua.'
            },
            'Kopi Arabika': {
                'perawatan': 'Siram teratur butuh naungan 30-50 persen. Beri pupuk organik dan NPK bergantian. Pemangkasan untuk bentuk.',
                'hama': 'Penggerek buah kopi. Petik buah yang terserang dan musnahkan. Gunakan perangkap feromon.',
                'hindari': 'Hindari sinar matahari penuh. Jangan menanam tanpa pohon pelindung.'
            },
            'Rosemary': {
                'perawatan': 'Siram saat tanah kering. Butuh sinar penuh. Pemangkasan untuk merangsang pertumbuhan. Pupuk minimal.',
                'hama': 'Jarang terkena hama. Awasi kutu daun kadang.',
                'hindari': 'Hindari penyiraman berlebihan. Jangan menanam di tanah yang terlalu lembab.'
            }
        }
    }
}

# Inisialisasi session state
def init_session_state():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = ""
    if 'tasks' not in st.session_state:
        st.session_state.tasks = [
            {'name': 'Penyiraman', 'time': '07:00', 'icon': '💧', 'done': False},
            {'name': 'Pemupukan', 'time': '10:00', 'icon': '🌱', 'done': False},
            {'name': 'Pemangkasan', 'time': '13:00', 'icon': '✂️', 'done': False},
            {'name': 'Pengecekan Hama', 'time': '16:00', 'icon': '🐞', 'done': False}
        ]
    if 'last_notification' not in st.session_state:
        st.session_state.last_notification = datetime.now()

def login_page():
    st.markdown('<div style="text-align: center; margin-top: 50px;">', unsafe_allow_html=True)
    st.markdown('<h1 style="color: #2d6a4f; font-family: Poppins; font-size: 42px;">🌱 Smart Planting Project</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6c757d; font-size: 18px;">Panduan Menanam Tanaman</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        username = st.text_input("Username", placeholder="Masukkan username")
        password = st.text_input("Password", placeholder="Masukkan password", type="password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button("🔐 Login", use_container_width=True, type="primary"):
            if username and password:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.rerun()
            else:
                st.error("❌ Username dan Password harus diisi!")

def main_app():
    col_header1, col_header2 = st.columns([4, 1])
    
    with col_header1:
        st.markdown(f'''
        <div class="main-header">
            <h1 class="main-title">🌱 Smart Planting Project</h1>
            <p class="main-subtitle">Panduan Lengkap Menanam Tanaman</p>
        </div>
        ''', unsafe_allow_html=True)
    
    with col_header2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"**👤 {st.session_state.username}**")
        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.rerun()
    
    check_notification()
    
    col_left, col_right = st.columns([2.5, 1.5])
    
    with col_left:
        st.markdown("### 🌿 Pilih Tanaman")
        
        dataran_list = list(PLANT_DATA.keys())
        selected_dataran = st.selectbox(
            "Jenis Dataran:",
            ["-- Pilih Dataran --"] + dataran_list
        )
        
        if selected_dataran != "-- Pilih Dataran --":
            kategori_list = list(PLANT_DATA[selected_dataran].keys())
            selected_kategori = st.selectbox(
                "Kategori Tanaman:",
                ["-- Pilih Kategori --"] + kategori_list
            )
            
            if selected_kategori != "-- Pilih Kategori --":
                tanaman_list = list(PLANT_DATA[selected_dataran][selected_kategori].keys())
                selected_tanaman = st.selectbox(
                    "Nama Tanaman:",
                    ["-- Pilih Tanaman --"] + tanaman_list
                )
                
                if selected_tanaman != "-- Pilih Tanaman --":
                    display_plant_info(selected_dataran, selected_kategori, selected_tanaman)
    
    with col_right:
        st.markdown("### 📅 Jadwal Perawatan Harian")
        
        for i, task in enumerate(st.session_state.tasks):
            task_class = "task-card-done" if task['done'] else "task-card"
            name_class = "task-name-done" if task['done'] else "task-name"
            time_class = "task-time-done" if task['done'] else "task-time"
            
            st.markdown(f'''
            <div class="{task_class}">
                <p class="{name_class}">{task['icon']} {task['name']}</p>
                <p class="{time_class}">⏰ {task['time']} WIB</p>
            </div>
            ''', unsafe_allow_html=True)
            
            button_label = "✓ Batal" if task['done'] else "✓ Selesai"
            
            if st.button(button_label, key=f"task_{i}", use_container_width=True):
                st.session_state.tasks[i]['done'] = not st.session_state.tasks[i]['done']
                st.rerun()
        
        st.markdown('''
        <div class="tips-box">
            <p class="tips-text">💡 <strong>Tips:</strong><br>Selesaikan semua tugas untuk menjaga tanaman tetap sehat!</p>
        </div>
        ''', unsafe_allow_html=True)

def display_plant_info(dataran, kategori, tanaman):
    info = PLANT_DATA[dataran][kategori][tanaman]
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown(f'''
    <div class="info-card info-card-perawatan">
        <h3 class="info-title">💧 Cara Perawatan</h3>
        <p class="info-text">{info['perawatan']}</p>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown(f'''
    <div class="info-card info-card-hama">
        <h3 class="info-title">🐛 Menghindari Hama & Penyakit</h3>
        <p class="info-text">{info['hama']}</p>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown(f'''
    <div class="info-card info-card-hindari">
        <h3 class="info-title" style="color: white;">⚠️ Yang Harus Dihindari</h3>
        <p class="info-text" style="color: white;">{info['hindari']}</p>
    </div>
    ''', unsafe_allow_html=True)
    
    export_to_csv(dataran, kategori, tanaman, info)

def export_to_csv(dataran, kategori, tanaman, info):
    df = pd.DataFrame({
        'Dataran': [dataran],
        'Kategori': [kategori],
        'Tanaman': [tanaman],
        'Perawatan': [info['perawatan']],
        'Hama': [info['hama']],
        'Hindari': [info['hindari']]
    })
    
    csv = df.to_csv(index=False, encoding='utf-8')
    
    st.download_button(
        label="📥 Export Data ke CSV",
        data=csv,
        file_name=f"smart_planting_{tanaman}.csv",
        mime="text/csv",
        use_container_width=True,
        type="primary"
    )

def check_notification():
    current_time = datetime.now()
    time_diff = (current_time - st.session_state.last_notification).total_seconds()
    
    if time_diff >= 180:
        incomplete_tasks = [t for t in st.session_state.tasks if not t['done']]
        
        if incomplete_tasks:
            st.markdown('''
            <div class="notification-box">
                <p class="notification-text">🌱 Hei! Apakah kamu masih sayang dengan tumbuhanmu?<br>Ada tugas perawatan yang belum selesai!</p>
            </div>
            ''', unsafe_allow_html=True)
            
        st.session_state.last_notification = current_time

def main():
    init_session_state()
    
    if not st.session_state.logged_in:
        login_page()
    else:
        main_app()

if __name__ == "__main__":
    main()
