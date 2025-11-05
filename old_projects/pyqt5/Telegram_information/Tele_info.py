import os,sys,datetime,re
d='%Y-%m-%d'
n=datetime.datetime.now()
Date=n.strftime(d)
try:import requests
except ModuleNotFoundError:os.system("pip install requests")
import random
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
        uic.loadUi('helper.ui', self)
        self.form_style()
        self.start.clicked.connect(self.Tele_info)
        self.myc.clicked.connect(self.rights)
        self.listWidget_2.addItem(Date)
        label1=QLabel(self)
        label1.move(229,116)
        self.text=pyqtSignal(str)
        QMessageBox.warning(self, 'Hello There', 'https://github.com/filza2')
    def form_style(self):
        self.setWindowTitle("TeleGram iNfo")
        self.setFixedSize(285,385)
        self.setWindowIcon(QIcon('t.jpg'))
    def rights(self):
        webbrowser.open("https://github.com/filza2")
    def Tele_info(self):
        user=self.user_enter.text()
        req=requests.get(f"https://t.me/{user}")
        try:
            if req.text.find('If you have <strong>Telegram</strong>, you can contact <a class="tgme_username_link"')>=0:
                QMessageBox.warning(self, "Error", "user Not Found !")
            else:
                try:
                    username=re.findall(f'<title>Telegram: Contact (.*?)</title>',req.text)[0]
                    name=re.findall(f'<meta property="og:title" content="(.*?)">',req.text)[0]
                    description=re.findall(f'<meta property="og:description" content="(.*?)">',req.text)[0]
                    try:
                        subscribers_count=re.findall(f'<div class="tgme_page_extra">(.*?)</div>',req.text)[0]
                        fullinf=str(f'[+] username: [{username}]\n[+] name: [{name}]\n[+] description: [{description}]\n[+] subscribers count: [{subscribers_count}]\n------------------------')
                        self.listWidget.addItem(fullinf)
                    except:
                        fullinf=str(f'[+] username: [{username}]\n[+] name: [{name}]\n[+] description: [{description}]\n------------------------')
                        self.listWidget.addItem(fullinf)
                except:
                    QMessageBox.warning(self, "Error", "Enter a valid username to start !")
        except:
            QMessageBox.warning(self, "Error", "UNKNOWN ERROR RETRY LATER !!")
def main():
    app=QtWidgets.QApplication(sys.argv)
    window=MainApp()
    window.show()
    app.exec_()
if __name__ == '__main__':
    main()