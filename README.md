# Proiect Snake — listă de sarcini

## 1. Prototip Pygame — făcut de coleg

- [x] Deschidere fereastră de 625 × 625 pixeli pentru o tablă de 25 × 25 căsuțe.
- [x] Afișare cap verde și măr roșu, cu poziții inițiale aleatorii.
- [x] Control cu săgețile și tastele WASD.
- [x] Deplasare automată în direcția aleasă după prima apăsare.
- [x] Redesenenarea ferestrei și închiderea jocului cu X.
- [x] Limită fixă de 10 cadre pe secundă.

## 2. Versiunea în terminal — responsabil: ___

- [ ] Desenează tabla, capul, corpul și mărul cu caractere.
- [ ] Leagă tastele de deplasarea șarpelui.
- [ ] Afișează scorul și mesajul de final.
- [ ] Permite ieșirea din joc. Putem porni de la bucla cu `exit` pe care o avem deja.
- [ ] Leagă interfața din terminal de regulile jocului și testează o partidă completă.

## 3. Regulile jocului — responsabil: ___

- [ ] Reprezintă șarpele ca o listă de poziții și mută tot corpul odată cu capul.
- [ ] Blochează întoarcerea direct în direcția opusă când șarpele are corp.
- [ ] Detectează când capul ajunge pe măr, mărește șarpele și adaugă un punct.
- [ ] Generează următorul măr doar pe o căsuță liberă și încheie partida cu victorie dacă tabla s-a umplut.
- [ ] Încheie partida dacă șarpele lovește peretele sau propriul corp.
- [ ] Adaugă reglarea vitezei. Propunere: lent, normal și rapid.

## 4. Completarea versiunii Pygame — responsabil: ___

- [ ] Folosește aceleași reguli ca în versiunea din terminal.
- [ ] Desenează toate segmentele șarpelui și afișează scorul.
- [ ] Adaugă alegerea vitezei și mesajul de final în fereastră.
- [ ] Opțional: adaugă restart cu R după finalul partidei.

## 5. Verificare și predare — responsabil: ___

- [ ] Testați mișcarea, mâncatul, creșterea, scorul, coliziunile și vitezele.
- [ ] Scrieți în README ce trebuie instalat, cum pornește fiecare versiune și ce taste se folosesc.
- [ ] Verificați că ambele versiuni pornesc dintr-o copie nouă a proiectului de pe GitHub.

**Ordinea de lucru:** regulile și interfața din terminal pot fi făcute în paralel.
Terminați întâi jocul în terminal, cum cere enunțul, apoi folosiți aceleași
reguli ca să completați prototipul Pygame.