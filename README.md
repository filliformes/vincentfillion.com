# vincentfillion.com

## Modifier le texte (sans rien installer)

1. Ouvre [tools/content.py sur GitHub](https://github.com/filliformes/vincentfillion.com/blob/main/tools/content.py) et clique sur le crayon (« Edit this file »).
2. Change le texte entre guillemets. Chaque texte existe en deux versions : `"fr": "..."` et `"en": "..."`. Garde les guillemets et les virgules.
3. Clique sur « Commit changes ». Le site se reconstruit tout seul et la nouvelle version est en ligne en une minute environ (onglet *Actions* pour suivre).

Les noms de groupes, d'instruments et d'œuvres deviennent des liens tout seuls, partout où ils apparaissent dans le texte. La liste est à la fin de `content.py` (`MENTIONS`) : ajoute une ligne pour lier un nouveau nom.

Si une modification casse quelque chose (guillemet oublié, par exemple), l'onglet *Actions* affiche une croix rouge et l'ancienne version du site reste en ligne.


A static site, bilingual (French first, English option). It has no framework, no tracking and no build server.

## Edit, build, preview

1. Edit the text in `tools/content.py`. Every string is either plain or `{"fr": ..., "en": ...}`.
2. Rebuild the pages (Python 3, standard library only):
   ```
   python tools/build.py
   ```
3. Preview locally at http://localhost:8080/fr/:
   ```
   python -m http.server 8080
   ```

To add photos, put the originals anywhere in the project, add a line to `JOBS` in `tools/optimize_images.py`, then run `python tools/optimize_images.py`. It writes WebP copies to `assets/media/`, about 30 to 200 KB each. The originals (196 MB) are git-ignored and never deployed.

| What | Where |
|---|---|
| Pages (generated, do not hand-edit) | `fr/`, `en/`, `index.html`, `404.html` |
| Old Wix URLs (`/bio`, `/projets`, …) redirecting to the new pages | `bio/`, `projets/`, `musique/`, `contact/`, `octocosm-e/` |
| Styles | `assets/css/style.css` |
| Behaviour: knobs, dither screen, drone, pads, tape deck | `assets/js/main.js` |
| Web images | `assets/media/` |

## Moving off Wix (about $450 CAD/yr down to about $20 CAD/yr)

1. **Hosting: GitHub Pages (free).** Create a public repo (for example `filliformes/vincentfillion.com`) and push this folder. Then go to Settings → Pages → Deploy from branch `main` / root.
2. **Custom domain.** Add a `CNAME` file containing `vincentfillion.com`, then set the same domain in Settings → Pages and tick "Enforce HTTPS".
3. **Domain.** Transfer `vincentfillion.com` out of Wix to an at-cost registrar such as Cloudflare Registrar or Porkbun, which charge about $15 to $20 CAD per year. Unlock the domain in Wix and request the transfer code. Before or after the transfer, set these DNS records:
   - `A` records for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `CNAME` for `www`: `filliformes.github.io`
4. **Email.** If your address uses the domain, check before the move that the Wix plan doesn't also carry your email. (`vfillion.av@gmail.com` is unaffected.)
5. Once the new site is live on the domain, cancel the Wix premium plan.
