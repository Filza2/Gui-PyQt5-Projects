import os,sys,datetime
d='%Y-%m-%d'
n=datetime.datetime.now()
Date=n.strftime(d)
from time import sleep
try:import requests
except ModuleNotFoundError:os.system("pip install requests")
try:import webbrowser
except ModuleNotFoundError:os.system("pip install webbrowser")
try:
    from PyQt5 import QtWidgets,uic
    from PyQt5.QtWidgets import *
    from PyQt5.QtCore import *
    from PyQt5.QtGui import *
except ModuleNotFoundError:os.system("pip install PyQt5")
class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        global label1
        super(MainApp, self).__init__()
        uic.loadUi('downhelper.ui', self)
        self.form_style()
        self.start.clicked.connect(self.proxy_downlodaer)
        self.myc.clicked.connect(self.rights)
        self.listWidget_2.addItem(Date)
        label1=QLabel(self)
        label1.move(229,116)
        self.text=pyqtSignal(str)
        QMessageBox.warning(self,'Hello There','https://github.com/filza2')
    def form_style(self):
        self.setWindowTitle("Proxy Downloader")
        self.setFixedSize(353,398)
        self.setWindowIcon(QIcon('PRX_HELPER.jpg'))
    def rights(self):webbrowser.open("https://github.com/filza2")
    def proxy_downlodaer(self):
        try:
            v=self.comboBox.currentText()
            try:
                if v=='GitHub File   - No Need for Vpn':
                    head={
                        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
                        'accept-encoding': 'gzip, deflate, br',
                        'accept-language': 'en-US,en;q=0.9',
                        'referer': 'https://github.com/ShiftyTR/Proxy-List/blob/master/http.txt',
                        'sec-ch-ua': '"Google Chrome";v="89", "Chromium";v="89", ";Not A Brand";v="99"',
                        'sec-ch-ua-mobile': '?0',
                        'sec-fetch-dest': 'document',
                        'sec-fetch-mode': 'navigate',
                        'sec-fetch-site': 'cross-site',
                        'sec-fetch-user': '?1',
                        'upgrade-insecure-requests': '1',
                        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'}
                    req=requests.get(f'https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt',headers=head).text
                    for i in range(100):
                        sleep(0.080)
                        self.progressBar.setValue(i + 1)
                    with open('proxy.txt','w') as file:
                        file.write(req)
                    self.listWidget.addItem('')
                    self.listWidget.addItem(req)
                    QMessageBox.warning(self, "Proxy-Downloader", "Done Downloading The proxy's")
                elif v=='Proxy Scrap  - Need Vpn':
                    req1=requests.get(f'https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all').text
                    for i in range(100):
                        sleep(0.080)
                        self.progressBar.setValue(i + 1)
                    with open('proxy.txt','w') as file:
                        file.write(req1)
                    self.listWidget.addItem('')
                    self.listWidget.addItem(req1)
            except requests.exceptions.ConnectionError:
                QMessageBox.warning(self,"Error","Please Use a VPN To Download Proxy's From Proxy Scrap")
        except:
            QMessageBox.warning(self,"Error","Error !!")
def main():
    app=QtWidgets.QApplication(sys.argv)
    window=MainApp()
    window.show()
    app.exec_()
if __name__ == '__main__':
    main()