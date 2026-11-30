# Solutech Mini

Version minimaliste de l’application mobile : une coque native Android/iOS qui ouvre
l’espace web Solutech dans une Web View. Aucune donnée n’est stockée dans l’application :
les comptes, les rôles et les paiements restent sur le serveur.

## Premier lancement

1. Saisir l’adresse HTTPS du serveur Solutech, par exemple
   `https://VOTRE-COMPTE.pythonanywhere.com`.
2. Appuyer sur **Ouvrir Solutech** et se connecter avec son compte habituel.

L’adresse est conservée sur l’appareil. Le bouton **Changer l’adresse** permet de la
modifier. Un lien `?url=https://...` peut aussi préremplir le champ.

## Construction

```powershell
npm.cmd install
npx cap add android
npx cap add ios
npx cap sync
```

Pour obtenir un APK de test :

```powershell
cd android
.\gradlew.bat assembleDebug
```

L’APK se trouve dans `android/app/build/outputs/apk/debug/app-debug.apk`.

La compilation iOS nécessite un Mac avec Xcode : ouvrir `ios/App/App.xcworkspace`,
signer avec l’identifiant `com.solutech.mini`, puis archiver.

## Sécurité

- Seules les adresses `https://` sont acceptées, sauf `localhost` / `127.0.0.1` pour les
  essais.
- `capacitor.config.json` autorise temporairement toute navigation (`allowNavigation: ["*"]`)
  parce que l’adresse est choisie au premier lancement. Remplacer `["*"]` par le domaine
  exact avant une distribution publique.
- Les identifiants ne sont jamais enregistrés dans l’application.
