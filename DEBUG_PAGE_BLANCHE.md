# 🔍 Debug Page Blanche - Guide de Diagnostic

## ✅ Corrections Appliquées

1. **ErrorBoundary ajouté** - Capture les erreurs React et affiche un message clair
2. **Timeout de sécurité** - Le loading ne peut plus rester bloqué plus de 10 secondes
3. **Cleanup function** - Évite les race conditions dans AuthContext
4. **Logs de débogage** - Ajoutés pour identifier le problème
5. **Amélioration du composant Loading** - Plus visible avec texte

## 🔧 Comment Déboguer

### 1. Ouvrir la Console du Navigateur

1. Ouvrez http://localhost:3001 dans votre navigateur
2. Appuyez sur `F12` ou `Cmd+Option+I` (Mac) pour ouvrir les DevTools
3. Allez dans l'onglet **Console**
4. Regardez les messages d'erreur (en rouge)

### 2. Vérifier les Erreurs Communes

#### Erreur: "Cannot read property 'X' of undefined"
- **Cause**: Un composant essaie d'accéder à une propriété qui n'existe pas
- **Solution**: Vérifier les imports et les props

#### Erreur: "Network Error" ou "ERR_NETWORK"
- **Cause**: Le backend n'est pas accessible
- **Solution**: Vérifier que Django tourne sur le port 8000
  ```bash
  curl http://localhost:8000/api/
  ```

#### Erreur: "useAuth must be used within an AuthProvider"
- **Cause**: Un composant utilise `useAuth()` en dehors du `AuthProvider`
- **Solution**: Vérifier la structure de `App.jsx`

#### Erreur: "Failed to fetch" ou CORS
- **Cause**: Problème de CORS entre frontend et backend
- **Solution**: Vérifier que le backend autorise le port 3001

### 3. Vérifier l'Onglet Network

1. Dans les DevTools, allez dans l'onglet **Network**
2. Rechargez la page (F5)
3. Regardez les requêtes :
   - `/api/auth/profile/` devrait être appelée si un token existe
   - Vérifiez le statut (200 = OK, 401 = non autorisé, etc.)

### 4. Vérifier l'Onglet React DevTools

Si vous avez l'extension React DevTools installée :
1. Ouvrez l'onglet **Components**
2. Cherchez `AuthProvider` et vérifiez l'état :
   - `loading` devrait être `false` après quelques secondes
   - `user` devrait être `null` si pas connecté
   - `token` devrait correspondre à localStorage

## 🚨 Solutions Rapides

### Solution 1: Vider le Cache et Recharger

```javascript
// Dans la console du navigateur :
localStorage.clear()
location.reload()
```

### Solution 2: Vérifier que le Backend Fonctionne

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
python manage.py runserver

# Devrait afficher: "Starting development server at http://127.0.0.1:8000/"
```

### Solution 3: Vérifier les Logs du Serveur Vite

Dans le terminal où tourne `npm run dev`, regardez les erreurs.

### Solution 4: Mode Développement Simplifié

Créez un fichier `App.test.jsx` temporaire :

```jsx
// frontend/src/App.test.jsx
export default function App() {
  return <div>Test - Si vous voyez ceci, React fonctionne!</div>
}
```

Puis modifiez `main.jsx` temporairement pour utiliser `App.test` au lieu de `App`.

## 📋 Checklist de Vérification

- [ ] Backend Django tourne sur le port 8000
- [ ] Frontend Vite tourne sur le port 3001
- [ ] Pas d'erreurs dans la console du navigateur
- [ ] Les requêtes API apparaissent dans l'onglet Network
- [ ] Le composant Loading s'affiche puis disparaît
- [ ] ErrorBoundary capture les erreurs si elles existent

## 🐛 Si Rien Ne Fonctionne

1. **Arrêter tous les serveurs**
2. **Nettoyer les caches** :
   ```bash
   cd frontend
   rm -rf node_modules/.vite
   rm -rf dist
   npm run dev
   ```

3. **Vérifier les versions** :
   ```bash
   node --version  # Devrait être >= 16
   npm --version
   ```

4. **Créer un test minimal** :
   Modifiez `main.jsx` temporairement :
   ```jsx
   ReactDOM.createRoot(document.getElementById('root')).render(
     <div style={{padding: '20px', fontSize: '24px'}}>
       ✅ React fonctionne! Le problème vient d'ailleurs.
     </div>
   )
   ```

Si ce test fonctionne, le problème vient de `App.jsx` ou d'un de ses composants.

## 📞 Informations à Fournir pour Aide

Si le problème persiste, fournissez :
1. Les erreurs de la console (copier/coller)
2. Les requêtes Network qui échouent
3. Le contenu de `localStorage` (dans Application > Local Storage)
4. Les logs du terminal Vite
