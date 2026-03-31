# ML Project Folder — Sample Project 1

Raccolta di notebook Jupyter e script Python organizzati in due macro-aree: **Computer Vision con OpenCV** e **Data Science con NumPy/Pandas**. Il progetto è strutturato come percorso di apprendimento progressivo, dalla manipolazione di array e immagini fino ad algoritmi di object detection e tracking in video.

---

## Struttura del progetto

```
samplePrj1/
│
├── ComputerVision_OpenCV/          # Elaborazione immagini e video con OpenCV
│   ├── Section6-Object_Detection/  # Rilevamento di oggetti e feature
│   ├── Section7-Object-Tracking/   # Tracking di oggetti in video
│   └── images/                     # Asset immagine per i notebook
│
├── MatPlotLib_BootcampAI/          # Visualizzazione dati e manipolazione immagini con Matplotlib
│
├── *.ipynb                         # Notebook NumPy e Pandas (root)
└── *.csv                           # Dataset di esempio
```

---

## 1. `MatPlotLib_BootcampAI/`

### `matplol1.ipynb`
Introduzione alla manipolazione di immagini trattandole come array NumPy multidimensionali.

- Caricamento immagine tramite **PIL** e conversione in `ndarray` NumPy (shape `H x W x 3`)
- Operazioni statistiche sull'array: `min()`, `max()`, `mean()` per canale
- Isolamento e visualizzazione dei singoli canali RGB tramite slicing (`img[:, :, 0]`)
- Rendering con **Matplotlib** applicando colormap dedicate per canale

---

## 2. `ComputerVision_OpenCV/`

Percorso completo su OpenCV, strutturato dal disegno primitivo fino agli algoritmi di tracking.

### Fondamentali

#### `testOpenCV.ipynb`
Primitive di disegno su canvas con OpenCV.
- Creazione di immagine blank (`np.zeros`)
- Disegno di forme geometriche: rettangoli, cerchi, linee, poligoni (`cv2.polylines`)
- Rendering testo con anti-aliasing (`cv2.LINE_AA`)
- Gestione del parametro `thickness=-1` per forme piene

#### `lesson14.ipynb`
Edge detection e morfologia — primo approccio.
- Operatore **Sobel** (assi X e Y separati) per derivate direzionali
- **Laplaciano** per derivata seconda (rileva variazioni brusche di intensità)
- Blending di gradient map con `cv2.addWeighted`
- **Sogliatura binaria** e **gradiente morfologico** (dilation − erosion)

#### `LESSON18_DRAW_CIRCLES-QUADS.py` · `drawEmptyCircles.py`
Disegno interattivo via callback mouse.
- `cv2.setMouseCallback()` per intercettare `EVENT_LBUTTONDOWN`, `EVENT_RBUTTONDOWN`, `EVENT_MOUSEMOVE`
- Gestione stato con flag globale `drawing` per il tracciamento drag-and-drop di rettangoli
- `drawEmptyCircles.py`: carica `atlas1.jpg`, scala a 60% (`fx=0.6, fy=0.6`), disegna cerchi (r=50, thickness=10) al click

#### `EXAM_LESSON19.ipynb`
Trasformazioni geometriche e compositing.
- Flip orizzontale, verticale, combinato (`cv2.flip`)
- Resize con controllo dell'aspect ratio
- Estrazione **ROI** rettangolare tramite slicing NumPy
- Riempimento poligonale e overlay con operazioni bitwise

#### `LESSON22+.ipynb`
Mascheratura e compositing avanzato.
- Operazioni bitwise: `AND`, `OR`, `NOT` per maschere binarie
- Conversione spazio colore BGR → Grayscale / RGB
- Inversione maschera con `cv2.bitwise_not`
- Compositing ROI-based: estrazione di regioni selettive e sovrapposizione

### Image Processing

#### `Image_Processing_part2.ipynb`
Filtri spaziali e correzione gamma.
- **Blur uniforme** (media aritmetica del kernel)
- **Gaussian blur**: convoluzione con kernel gaussiano, controllo `sigmaX/sigmaY`
- **Median blur**: filtraggio mediano, ottimale per rumore salt-and-pepper
- **Bilateral filter**: blur edge-preserving — sfuma le aree omogenee senza intaccare i bordi
- **Gamma correction**: `I_out = I_in^(1/γ)` tramite LUT (`cv2.LUT`)
- Convoluzione con kernel personalizzato via `cv2.filter2D`

#### `Gradients(29).ipynb`
Analisi dei gradienti di intensità.
- Gradienti direzionali con **Sobel** (ksize configurabile)
- Rilevamento bordi con **Laplaciano**
- Heatmap della magnitudo del gradiente
- Filtro per soglia per sopprimere i bordi deboli

#### `Histograms(30+).ipynb`
Analisi e normalizzazione dell'istogramma.
- `cv2.calcHist()` su canali BGR e HSV con 256 bin
- Mascheratura per istogrammi regionali
- **Histogram equalization** (`cv2.equalizeHist`) per redistribuire il contrasto
- Conversione HSV e equalizzazione sul solo canale Value (V) per preservare cromaticità

#### `Morphological_Operators(28)+.ipynb`
Morfologia matematica su immagini binarie e in scala di grigi.
- **Erosion**: riduce le regioni bianche (rimuove dettagli piccoli)
- **Dilation**: espande le regioni bianche
- **Opening** (erosion + dilation): rimozione rumore sale-e-pepe
- **Closing** (dilation + erosion): riempimento buchi nel foreground
- **Morphological gradient** (dilation − erosion): contorni netti
- Kernel custom (`np.ones((5,5), dtype=np.uint8)`), iterazioni configurabili

---

### `Section6-Object_Detection/`

#### `42+_Template_Matching_+_Corner_Detection.ipynb`
Template matching e rilevamento angoli.
- **Template Matching**: 6 metodi OpenCV (`TM_CCOEFF`, `TM_CCOEFF_NORMED`, `TM_CCORR`, `TM_CCORR_NORMED`, `TM_SQDIFF`, `TM_SQDIFF_NORMED`); `minMaxLoc()` per estrarre la posizione del match migliore
- **Harris Corner Detector**: `cv2.cornerHarris(blockSize, ksize, k=0.04)` — k è il parametro di sensibilità Harris; threshold al 1% del massimo
- **Shi-Tomasi**: `cv2.goodFeaturesToTrack(maxCorners, qualityLevel, minDistance)` — più stabile di Harris per il tracking

#### `45+_Edge_Grid_Contour_Detection.ipynb`
Rilevamento bordi, griglie e contorni con gerarchia.
- **Canny Edge Detection**: soglie calcolate automaticamente via mediana del pixel (`lower = 0.66 * median`, `upper = 1.33 * median`)
- **Chessboard Detection**: `cv2.findChessboardCorners` con dimensioni griglia
- **Circle Grid Detection**: `cv2.findCirclesGrid` con flag `CALIB_CB_SYMMETRIC_GRID`
- **Contour Detection**: `cv2.findContours` con `RETR_CCOMP` — restituisce gerarchia padre-figlio (contorni esterni vs. interni)

#### `48+_FeatureMatching.ipynb`
Estrazione e matching di feature locali.
- **ORB** (Oriented FAST + Rotated BRIEF): descrittori binari a 128 bit, invarianza alla scala e rotazione, distanza di Hamming
- **SIFT** (Scale-Invariant Feature Transform): descrittori floating-point a 128 dim, più precisi
- **BFMatcher** con distanza Hamming (ORB) o Euclidea (SIFT)
- **FLANNBasedMatcher** con KD-Tree per dataset grandi
- **Lowe's Ratio Test** (threshold 0.75): filtra i falsi positivi confrontando il rapporto tra il 1° e 2° nearest neighbor (kNN con k=2)

#### `50+_Watershed_Algorithm.ipynb`
Segmentazione per watershed e conteggio dita.
- **Distance Transform** (`cv2.distanceTransform`, metrica Euclidea): calcola per ogni pixel bianco la distanza dal bordo più vicino
- **Sure foreground/background**: threshold sulla distance map + dilation per il background
- **Connected Components** (`cv2.connectedComponents`): etichettatura delle regioni
- **Watershed**: tratta l'immagine come mappa topografica, segmenta gli oggetti sovrapposti
- **Applicazione**: conteggio dita con `cv2.convexHull` e analisi contorni nella ROI circolare

#### `53+_Face_Detection.ipynb`
Rilevamento volti e occhi con classificatori a cascata.
- **Haar Cascade Classifiers**: classificatori pre-addestrati XML (Viola-Jones)
- `detectMultiScale(scaleFactor=1.17, minNeighbors=5)`: piramide di immagini (riduzione 20% per livello), soppressione falsi positivi
- Blur gaussiano su regioni rilevate per privacy (es. targhe)

#### `Assessment_Capstone.ipynb` _(Section 6)_
Rilevamento e offuscamento targhe automobilistiche.
- Haar Cascade per targhe russe
- Estrazione ROI, applicazione **Gaussian blur** pesante (kernel 35×35, σ=0)
- Compositing del blur sull'immagine originale

---

### `Section7-Object-Tracking/`

#### `59+_Optical_Flow_LucasKanade_Farneback.ipynb`
Stima del flusso ottico per il tracking del moto.
- **Lucas-Kanade (sparse)**: `cv2.goodFeaturesToTrack` (Shi-Tomasi, maxCorners=10) + `cv2.calcOpticalFlowPyrLK` con piramide a 2 livelli, finestra di ricerca 200×200 px; disegna le traiettorie frame-to-frame
- **Farneback (dense)**: `cv2.calcOpticalFlowFarneback` — polynomial expansion, pyr_scale=0.5, 3 livelli; campo di moto convertito in coordinate polari (magnitudo + angolo); visualizzazione HSV: **hue = direzione**, **value = velocità**

#### `62+_MeanShift_CamShift_Tracking.ipynb`
Tracking basato su istogramma di colore.
- **Histogram Backprojection**: costruisce un modello di probabilità per pixel del target (istogramma HSV hue a 180 bin); proietta il modello su ogni nuovo frame
- **MeanShift**: trova il modo della distribuzione di probabilità nella finestra; window size fissa
- **CamShift** (Continuously Adaptive MeanShift): adatta dimensioni e angolo di rotazione della bounding box — ideale per oggetti che cambiano scala
- Criteri di terminazione: `TERM_CRITERIA_EPS` (ε=1) o `TERM_CRITERIA_COUNT` (10 iter)

#### `64_API_x_Tracking.ipynb`
API unificata per tracking multi-algoritmo.
- Interfaccia comune `tracker.init(frame, bbox)` / `tracker.update(frame)` per tutti gli algoritmi OpenCV
- **Tracker disponibili**: `TrackerMIL`, `TrackerKCF`, `TrackerCSRT` (moderni); `Boosting`, `MedianFlow`, `TLD` (legacy)
- Selezione ROI interattiva con `cv2.selectROI()`

#### `Assessment_Capstone.ipynb` _(Section 7)_
Conteggio dita via segmentazione sfondo e analisi convex hull.
- **Background modeling**: `cv2.accumulateWeighted` — media mobile esponenziale su 60 frame
- **Differencing**: `cv2.absdiff(background, frame)` per isolare la mano
- **Convex Hull**: `cv2.convexHull` sulle estremità della mano per delimitare i punti-dita
- **ROI circolare**: maschera circolare centrata nel palmo (raggio = distanza Euclidea al punto più lontano)
- Conteggio contorni sopra il polso (Euclidean distance via `sklearn.metrics.pairwise`)

---

## 3. NumPy & Pandas (root)

### NumPy

#### `ZTM_numpy1.ipynb`
Fondamentali di NumPy.
- Creazione array: `np.array()`, `np.arange()`, `np.zeros()`, `np.random`
- Attributi: `shape`, `ndim`, `dtype`, `size`
- Operazioni matriciali: trasposta, prodotto scalare (`np.dot`)
- Broadcasting e operazioni element-wise

#### `numpy-exercises.ipynb`
Esercizi avanzati su NumPy.
- Reshaping, slicing, indicizzazione booleana
- Generazione numeri random con seed fisso (riproducibilità)
- Funzioni statistiche: `mean`, `std`, `var`, `min`, `max`, `argmin`, `argmax`
- Sorting (`np.sort`, `np.argsort`)
- Algebra lineare: dot product, trasposta

---

### Pandas

#### `Introduction-to-pandas.ipynb`
Introduzione a Series e DataFrame.
- Creazione `Series` (array 1D con label) e `DataFrame` da CSV
- Ispezione dati: `head()`, `value_counts()`
- Visualizzazione con `.plot()` e bar chart

#### `My_introduction_pandas.ipynb`
Relazione Series–DataFrame.
- Costruzione DataFrame combinando più `Series`
- Custom indexing e accesso per label
- Comprensione del DataFrame come collezione di Series allineate

#### `pandas-exercises.ipynb`
Workflow completo di data manipulation.
- Import/export CSV (`pd.read_csv`, `to_csv`)
- Ispezione: `describe()`, `info()`, `dtypes`, `nunique()`
- Selezione dati: `loc` (label-based), `iloc` (integer-based), filtering booleano
- **GroupBy** e aggregazioni (`mean`, `count`)
- Gestione valori mancanti: `fillna()`, `dropna()`, `isna()`
- Feature engineering: creazione e drop di colonne
- Analisi incrociata con `pd.crosstab()`
- Visualizzazione: istogrammi e line plot da DataFrame

---

## Stack tecnologico

| Libreria | Versione consigliata | Utilizzo |
|---|---|---|
| `opencv-python` | ≥ 4.8 | Computer Vision |
| `numpy` | ≥ 1.24 | Array computation |
| `pandas` | ≥ 2.0 | Data manipulation |
| `matplotlib` | ≥ 3.7 | Visualizzazione |
| `Pillow` | ≥ 10.0 | I/O immagini |
| `scikit-learn` | ≥ 1.3 | Metriche distanza |

## Setup ambiente

```bash
# Attivare l'ambiente Conda incluso
conda activate ./env

# Oppure installare le dipendenze in un nuovo env
pip install opencv-python numpy pandas matplotlib Pillow scikit-learn notebook
```
