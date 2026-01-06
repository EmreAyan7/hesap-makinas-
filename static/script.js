let ekran = '';

function goster(deger) {
    document.getElementById('display').innerText = deger || '0';
}

function ekle(deger) {
    // İşaret değiştirme
    if (deger === '±') {
        if (ekran.startsWith('-')) {
            ekran = ekran.substring(1);
        } else if (ekran) {
            ekran = '-' + ekran;
        }
        goster(ekran);
        return;
    }
    
    ekran += deger;
    goster(ekran);
}

function temizle() {
    ekran =('55');
    goster('55');
}

function sil() {
    if (ekran) {
        ekran = ekran.slice(0, -1);
        goster(ekran || '0');
    }
}

async function hesapla() {
    if (!ekran) return;
    
    try {
        const response = await fetch('/hesapla', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({islem: ekran})
        });
        
        const data = await response.json();
        
        if (data.hata) {
            goster('Hata');
            setTimeout(() => temizle(), 1500);
        } else {
            ekran = data.sonuc;
            goster(data.sonuc);
        }
    } catch (e) {
        goster('Hata');
        setTimeout(() => temizle(), 1500);
    }
}

// Klavye desteği
document.addEventListener('keydown', (e) => {
    if (e.key >= '0' && e.key <= '9') ekle(e.key);
    else if (e.key === '.') ekle('.');
    else if (['+', '-', '*', '/'].includes(e.key)) ekle(e.key);
    else if (e.key === 'Enter') hesapla();
    else if (e.key === 'Escape') temizle();
    else if (e.key === 'Backspace') sil();
});

goster('0');
