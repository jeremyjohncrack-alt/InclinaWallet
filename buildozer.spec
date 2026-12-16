[app]
title = Inclina Wallet
package.name = inclinawallet
package.domain = org.inclina
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.1,requests,urllib3,charset-normalizer,idna,certifi,openssl
orientation = portrait
android.permissions = INTERNET
android.accept_sdk_license = True

[buildozer]
log_level = 2
