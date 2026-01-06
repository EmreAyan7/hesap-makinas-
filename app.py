from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hesap Makinesi</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div class="calculator">
        <div class="display" id="display"></div>
        
        <div class="buttons">
            <button class="btn btn-clear" onclick="temizle()">C</button>
            <button class="btn btn-delete" onclick="sil()">⌫</button>
            <button class="btn btn-operator" onclick="ekle('%')">%</button>
            <button class="btn btn-operator" onclick="ekle('/')">÷</button>
            
            <button class="btn btn-number" onclick="ekle('7')">7</button>
            <button class="btn btn-number" onclick="ekle('8')">8</button>
            <button class="btn btn-number" onclick="ekle('9')">9</button>
            <button class="btn btn-operator" onclick="ekle('*')">×</button>
            
            <button class="btn btn-number" onclick="ekle('4')">4</button>
            <button class="btn btn-number" onclick="ekle('5')">5</button>
            <button class="btn btn-number" onclick="ekle('6')">6</button>
            <button class="btn btn-operator" onclick="ekle('-')">−</button>
            
            <button class="btn btn-number" onclick="ekle('1')">1</button>
            <button class="btn btn-number" onclick="ekle('2')">2</button>
            <button class="btn btn-number" onclick="ekle('3')">3</button>
            <button class="btn btn-operator" onclick="ekle('+')">+</button>
            
            <button class="btn btn-operator" onclick="ekle('±')">±</button>
            <button class="btn btn-number" onclick="ekle('0')">0</button>
            <button class="btn btn-number" onclick="ekle('.')">.</button>
            <button class="btn btn-equals" onclick="hesapla()">=</button>
        </div>
    </div>
    
    <script src="/static/script.js"></script>
</body>
</html>
    '''

@app.route('/hesapla', methods=['POST'])
def hesapla():
    try:
        veri = request.json
        islem = veri.get('islem', '')
        
        # Sıfıra bölme kontrolü
        if '/0' in islem.replace(' ', ''):
            return jsonify({'sonuc': None, 'hata': 'Sıfıra bölünemez'})
        
        # İşlemi hesapla
        sonuc = eval(islem)
        return jsonify({'sonuc': str(sonuc), 'hata': None})
    except ZeroDivisionError:
        return jsonify({'sonuc': None, 'hata': 'Sıfıra bölünemez'})
    except:
        return jsonify({'sonuc': None, 'hata': 'Hata'})

if __name__ == '__main__':
    app.run(debug=True, port=5500)
