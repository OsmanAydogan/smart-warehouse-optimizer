// Simulation Page - Adım Adım Kutu Yerleştirme

// Global variables
let simulationData = null;
let currentPriority = 'high';
let currentStep = 0;
let currentBoxes = [];
let isPlaying = false;
let playInterval = null;
let animationSpeed = 1000;

// Three.js variables
let scene, camera, renderer;
let lookAtTarget = null;
let targetRotationX = 0, targetRotationY = 0;
let mouseX = 0, mouseY = 0;
let isMouseDown = false;

// Renk paleti
const colors = {
    high: 0xff4444,
    medium: 0xffaa00,
    low: 0x4444ff,
    warehouse: 0x888888
};

// Sayfa yuklendiginde
document.addEventListener('DOMContentLoaded', function () {
    loadSimulationData();
    setupSpeedSlider();
});

// localStorage'dan veri yukle
function loadSimulationData() {
    const data = localStorage.getItem('simulationData');
    if (!data) {
        alert('Simülasyon verisi bulunamadı. Lütfen ana sayfadan simülasyonu çalıştırın.');
        return;
    }

    simulationData = JSON.parse(data);

    // Priority count'lari guncelle
    if (simulationData.placedBoxes) {
        const highCount = simulationData.placedBoxes.filter(b => b.priority === 'high' && b.placed).length;
        const mediumCount = simulationData.placedBoxes.filter(b => b.priority === 'medium' && b.placed).length;
        const lowCount = simulationData.placedBoxes.filter(b => b.priority === 'low' && b.placed).length;

        document.getElementById('highCount').textContent = highCount;
        document.getElementById('mediumCount').textContent = mediumCount;
        document.getElementById('lowCount').textContent = lowCount;
    }

    // Varsayılan olarak yüksek önceliği seç
    const firstBtn = document.querySelector('.priority-btn');
    if (firstBtn) firstBtn.classList.add('active');
    selectPriorityByName('high');
}

// Hız slider ayarı
function setupSpeedSlider() {
    const slider = document.getElementById('speedSlider');
    const valueDisplay = document.getElementById('speedValue');

    slider.addEventListener('input', function () {
        animationSpeed = parseInt(this.value);
        valueDisplay.textContent = (animationSpeed / 1000).toFixed(1) + 's';

        // Eğer oynatma devam ediyorsa, hızı güncelle
        if (isPlaying) {
            stopAnimation();
            startAnimation();
        }
    });
}

// Öncelik seçimi (buton click ile)
function selectPriority(priority) {
    // Buton stillerini guncelle
    document.querySelectorAll('.priority-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    if (event && event.currentTarget) {
        event.currentTarget.classList.add('active');
    }

    selectPriorityByName(priority);
}

// Öncelik seçimi (isimle)
function selectPriorityByName(priority) {
    currentPriority = priority;
    currentStep = 0;

    // Seçilen öncelik için kutuları filtrele
    if (simulationData && simulationData.placedBoxes) {
        currentBoxes = simulationData.placedBoxes.filter(box => box.priority === priority && box.placed);
        // Siralama numarasina gore sirala
        currentBoxes.sort((a, b) => (a.order || 0) - (b.order || 0));
    }

    // UI guncelle
    updateStepCounter();
    updateBoxList();
    updateBoxInfo();

    // 3D sahneyi baslat
    initScene();
    renderStep(currentStep);
}

// Adım sayaçını güncelle
function updateStepCounter() {
    document.getElementById('currentStep').textContent = currentStep;
    document.getElementById('totalSteps').textContent = currentBoxes.length;

    // Buton durumlarini guncelle
    document.getElementById('prevBtn').disabled = currentStep <= 0;
    document.getElementById('nextBtn').disabled = currentStep >= currentBoxes.length;
}

// Kutu listesini guncelle
function updateBoxList() {
    const listContainer = document.getElementById('boxList');
    listContainer.innerHTML = '';

    currentBoxes.forEach((box, index) => {
        const item = document.createElement('div');
        item.className = 'box-item';

        if (index < currentStep) {
            item.classList.add('done');
        } else if (index === currentStep) {
            item.classList.add('active');
        } else {
            item.classList.add('waiting');
        }

        item.textContent = `${index + 1}. ${box.id}`;
        item.onclick = () => goToStep(index);
        listContainer.appendChild(item);
    });
}

// Kutu bilgisini guncelle
function updateBoxInfo() {
    if (currentStep > 0 && currentStep <= currentBoxes.length) {
        const box = currentBoxes[currentStep - 1];
        document.getElementById('boxId').textContent = box.id;
        document.getElementById('boxDimensions').textContent = `${box.width} x ${box.length} x ${box.height} cm`;
        document.getElementById('boxPosition').textContent = `${box.x}, ${box.y}, ${box.z}`;
        document.getElementById('boxWeight').textContent = `${box.weight} kg`;
    } else {
        document.getElementById('boxId').textContent = '-';
        document.getElementById('boxDimensions').textContent = '-';
        document.getElementById('boxPosition').textContent = '-';
        document.getElementById('boxWeight').textContent = '-';
    }
}

// Sonraki adim
function nextStep() {
    if (currentStep < currentBoxes.length) {
        currentStep++;
        updateStepCounter();
        updateBoxList();
        updateBoxInfo();
        renderStep(currentStep);
    }
}

// Onceki adim
function previousStep() {
    if (currentStep > 0) {
        currentStep--;
        updateStepCounter();
        updateBoxList();
        updateBoxInfo();
        renderStep(currentStep);
    }
}

// Belirli bir adima git
function goToStep(index) {
    currentStep = index + 1;
    updateStepCounter();
    updateBoxList();
    updateBoxInfo();
    renderStep(currentStep);
}

// Animasyonu baslat
function startAnimation() {
    if (isPlaying) {
        stopAnimation();
        return;
    }

    isPlaying = true;
    document.getElementById('playBtn').textContent = 'Durdur';
    document.getElementById('playBtn').classList.remove('play');
    document.getElementById('playBtn').classList.add('stop');

    playInterval = setInterval(() => {
        if (currentStep < currentBoxes.length) {
            nextStep();
        } else {
            stopAnimation();
        }
    }, animationSpeed);
}

// Animasyonu durdur
function stopAnimation() {
    isPlaying = false;
    document.getElementById('playBtn').textContent = 'Başlat';
    document.getElementById('playBtn').classList.remove('stop');
    document.getElementById('playBtn').classList.add('play');

    if (playInterval) {
        clearInterval(playInterval);
        playInterval = null;
    }
}

// Three.js sahne kurulumu
function initScene() {
    const container = document.getElementById('viewerArea');
    container.innerHTML = '';

    // Sahne
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x1a1a2e);

    const warehouse = simulationData.warehouse;
    const w = parseFloat(warehouse['Genislik']);
    const h = parseFloat(warehouse['Yukseklik']);
    const l = parseFloat(warehouse['Uzunluk']);

    // Kamera
    camera = new THREE.PerspectiveCamera(75, container.offsetWidth / container.offsetHeight, 1, 5000);
    camera.position.set(w * 0.7, h * 1.2, l * 1.2);
    camera.lookAt(new THREE.Vector3(w / 2, h / 2, l / 2));

    // Renderer
    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(container.offsetWidth, container.offsetHeight);
    container.appendChild(renderer.domElement);

    // Isiklar
    const ambientLight = new THREE.AmbientLight(0x404040, 0.7);
    scene.add(ambientLight);
    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(w, h * 2, l);
    scene.add(directionalLight);

    // Depo cercevesi
    const edges = new THREE.EdgesGeometry(new THREE.BoxGeometry(w, h, l));
    const lineMaterial = new THREE.LineBasicMaterial({ color: 0xffffff, linewidth: 2 });
    const warehouseFrame = new THREE.LineSegments(edges, lineMaterial);
    warehouseFrame.position.set(w / 2, h / 2, l / 2);
    scene.add(warehouseFrame);

    // Zemin
    const floorGeometry = new THREE.PlaneGeometry(w, l);
    const floorMaterial = new THREE.MeshLambertMaterial({ color: 0x222222, transparent: true, opacity: 0.8 });
    const floor = new THREE.Mesh(floorGeometry, floorMaterial);
    floor.rotation.x = -Math.PI / 2;
    floor.position.set(w / 2, -0.1, l / 2);
    scene.add(floor);

    // Grid
    const gridHelper = new THREE.GridHelper(Math.max(w, l) * 1.2, 20, 0x444444, 0x333333);
    gridHelper.position.set(w / 2, 0, l / 2);
    scene.add(gridHelper);

    // Bolgeleri ciz
    createZones(w, h, l);

    // Kapi
    const doorGeometry = new THREE.PlaneGeometry(w * 0.33, h * 0.8);
    const doorMaterial = new THREE.MeshLambertMaterial({ color: 0x00ff00, transparent: true, opacity: 0.7 });
    const door = new THREE.Mesh(doorGeometry, doorMaterial);
    door.position.set(w / 2, h * 0.4, l);
    scene.add(door);

    lookAtTarget = new THREE.Vector3(w / 2, h / 2, l / 2);

    // Mouse kontrolleri
    setupControls();

    // Animasyon dongusu
    animate();
}

// Bolgeleri ciz
function createZones(w, h, l) {
    // Yuksek Oncelik Bolgesi (On - Kirmizi)
    const highZone = new THREE.PlaneGeometry(w, l * 0.2);
    const highMaterial = new THREE.MeshLambertMaterial({ color: 0xff4444, transparent: true, opacity: 0.15 });
    const highMesh = new THREE.Mesh(highZone, highMaterial);
    highMesh.rotation.x = -Math.PI / 2;
    highMesh.position.set(w / 2, 0.1, l * 0.9);
    scene.add(highMesh);

    // Orta Oncelik Bolgesi
    const medZone = new THREE.PlaneGeometry(w, l * 0.3);
    const medMaterial = new THREE.MeshLambertMaterial({ color: 0xffaa00, transparent: true, opacity: 0.15 });
    const medMesh = new THREE.Mesh(medZone, medMaterial);
    medMesh.rotation.x = -Math.PI / 2;
    medMesh.position.set(w / 2, 0.1, l * 0.65);
    scene.add(medMesh);

    // Dusuk Oncelik Bolgesi
    const lowZone = new THREE.PlaneGeometry(w, l * 0.5);
    const lowMaterial = new THREE.MeshLambertMaterial({ color: 0x4444ff, transparent: true, opacity: 0.15 });
    const lowMesh = new THREE.Mesh(lowZone, lowMaterial);
    lowMesh.rotation.x = -Math.PI / 2;
    lowMesh.position.set(w / 2, 0.1, l * 0.25);
    scene.add(lowMesh);
}

// Belirli adimi renderla
function renderStep(step) {
    if (!scene || !renderer || !camera) return;

    // Once mevcut kutulari temizle (depo ve zemin haric)
    const toRemove = [];
    scene.traverse(obj => {
        if (obj.userData && obj.userData.isBox) {
            toRemove.push(obj);
        }
    });
    toRemove.forEach(obj => scene.remove(obj));

    // Adim sayisina kadar olan kutulari ekle
    for (let i = 0; i < step && i < currentBoxes.length; i++) {
        const box = currentBoxes[i];
        addBoxToScene(box, i === step - 1);
    }

    renderer.render(scene, camera);
}

// Kutuyu sahneye ekle
function addBoxToScene(box, isLatest) {
    const color = colors[box.priority] || 0xffffff;
    const geometry = new THREE.BoxGeometry(box.width, box.height, box.length);

    // En son eklenen kutu icin parlak renk
    const opacity = isLatest ? 1.0 : 0.7;
    const material = new THREE.MeshPhongMaterial({
        color: color,
        opacity: opacity,
        transparent: true,
        emissive: isLatest ? color : 0x000000,
        emissiveIntensity: isLatest ? 0.3 : 0
    });

    const mesh = new THREE.Mesh(geometry, material);
    mesh.position.set(
        box.x + box.width / 2,
        box.z + box.height / 2,
        box.y + box.length / 2
    );
    mesh.userData.isBox = true;
    scene.add(mesh);

    // Kenar cizgisi
    const edges = new THREE.EdgesGeometry(geometry);
    const lineMaterial = new THREE.LineBasicMaterial({ color: isLatest ? 0xffffff : 0xaaaaaa, linewidth: 2 });
    const line = new THREE.LineSegments(edges, lineMaterial);
    line.position.copy(mesh.position);
    line.userData.isBox = true;
    scene.add(line);

    // En son kutu icin boyut cizgileri
    if (isLatest) {
        createDimensionLines(box);
    }
}

// Boyut cizgileri olustur - kutu kenarlarinda genislik, uzunluk, yukseklik goster
function createDimensionLines(box) {
    const offset = 5; // Kutudan uzaklik

    // Kutu kose pozisyonlari
    const x0 = box.x;
    const y0 = box.y;
    const z0 = box.z;
    const x1 = box.x + box.width;
    const y1 = box.y + box.length;
    const z1 = box.z + box.height;

    // GENISLIK (X ekseni - Kirmizi) - On kenarda
    createDimensionLine(
        new THREE.Vector3(x0, z0 - offset, y1 + offset),
        new THREE.Vector3(x1, z0 - offset, y1 + offset),
        0xff6b6b,
        box.width
    );

    // UZUNLUK (Y ekseni - Turkuaz) - Sag kenarda  
    createDimensionLine(
        new THREE.Vector3(x1 + offset, z0 - offset, y0),
        new THREE.Vector3(x1 + offset, z0 - offset, y1),
        0x4ecdc4,
        box.length
    );

    // YUKSEKLIK (Z ekseni - Sari) - Sag on kosede
    createDimensionLine(
        new THREE.Vector3(x1 + offset, z0, y1 + offset),
        new THREE.Vector3(x1 + offset, z1, y1 + offset),
        0xffe66d,
        box.height
    );
}

// Tek boyut cizgisi olustur - sadece cizgi ve deger
function createDimensionLine(start, end, color, value) {
    // Ana cizgi
    const points = [start, end];
    const lineGeometry = new THREE.BufferGeometry().setFromPoints(points);
    const lineMaterial = new THREE.LineBasicMaterial({ color: color, linewidth: 2 });
    const line = new THREE.Line(lineGeometry, lineMaterial);
    line.userData.isBox = true;
    scene.add(line);

    // Etiket (ortada) - sadece deger
    const midPoint = new THREE.Vector3().addVectors(start, end).multiplyScalar(0.5);
    createSimpleLabel(midPoint, value.toString(), color);
}

// Basit etiket - sadece sayi
function createSimpleLabel(position, text, color) {
    const canvas = document.createElement('canvas');
    const context = canvas.getContext('2d');
    canvas.width = 64;
    canvas.height = 32;

    // Seffaf arka plan
    context.clearRect(0, 0, canvas.width, canvas.height);

    // Metin
    const hexColor = '#' + color.toString(16).padStart(6, '0');
    context.fillStyle = hexColor;
    context.font = 'bold 22px Arial';
    context.textAlign = 'center';
    context.textBaseline = 'middle';
    context.fillText(text, canvas.width / 2, canvas.height / 2);

    const texture = new THREE.CanvasTexture(canvas);
    const material = new THREE.SpriteMaterial({ map: texture, transparent: true });
    const sprite = new THREE.Sprite(material);
    sprite.position.copy(position);
    sprite.scale.set(20, 10, 1);
    sprite.userData.isBox = true;
    scene.add(sprite);
}

// Kutu etiketi olustur - ID, boyut ve pozisyon goster
function createBoxLabel(box) {
    const canvas = document.createElement('canvas');
    const context = canvas.getContext('2d');
    canvas.width = 256;
    canvas.height = 96;

    // Arka plan
    context.fillStyle = 'rgba(20, 30, 40, 0.95)';
    context.fillRect(0, 0, canvas.width, canvas.height);
    context.strokeStyle = '#3b82f6';
    context.lineWidth = 3;
    context.strokeRect(0, 0, canvas.width, canvas.height);

    // Kutu ID (ust satir)
    context.fillStyle = '#ffffff';
    context.font = 'bold 22px Arial';
    context.textAlign = 'center';
    context.fillText(box.id, canvas.width / 2, 24);

    // Boyutlar (orta satir) - W x L x H
    context.font = '16px Arial';
    context.fillStyle = '#ff6b6b';
    context.textAlign = 'left';
    context.fillText('W:', 10, 50);
    context.fillStyle = '#ffffff';
    context.fillText(box.width, 35, 50);

    context.fillStyle = '#4ecdc4';
    context.fillText('L:', 75, 50);
    context.fillStyle = '#ffffff';
    context.fillText(box.length, 95, 50);

    context.fillStyle = '#ffe66d';
    context.fillText('H:', 135, 50);
    context.fillStyle = '#ffffff';
    context.fillText(box.height, 155, 50);

    context.fillStyle = '#8899a6';
    context.fillText('cm', 195, 50);

    // Pozisyon (alt satir) - X, Y, Z
    context.font = '14px Arial';
    context.fillStyle = '#ff6b6b';
    context.fillText('X:', 10, 78);
    context.fillStyle = '#ffffff';
    context.fillText(box.x, 30, 78);

    context.fillStyle = '#4ecdc4';
    context.fillText('Y:', 75, 78);
    context.fillStyle = '#ffffff';
    context.fillText(box.y, 95, 78);

    context.fillStyle = '#ffe66d';
    context.fillText('Z:', 140, 78);
    context.fillStyle = '#ffffff';
    context.fillText(box.z, 160, 78);

    const texture = new THREE.CanvasTexture(canvas);
    const material = new THREE.SpriteMaterial({ map: texture });
    const sprite = new THREE.Sprite(material);
    sprite.position.set(
        box.x + box.width / 2,
        box.z + box.height + 25,
        box.y + box.length / 2
    );
    sprite.scale.set(80, 30, 1);
    sprite.userData.isBox = true;
    scene.add(sprite);
}

// Mouse kontrolleri
function setupControls() {
    const canvas = renderer.domElement;

    canvas.addEventListener('mousedown', onMouseDown);
    canvas.addEventListener('mouseup', onMouseUp);
    canvas.addEventListener('mousemove', onMouseMove);
    canvas.addEventListener('wheel', onMouseWheel, { passive: false });
}

function onMouseDown(event) {
    isMouseDown = true;
    mouseX = event.clientX;
    mouseY = event.clientY;
}

function onMouseUp() {
    isMouseDown = false;
}

function onMouseMove(event) {
    if (!isMouseDown || !camera || !lookAtTarget) return;

    const deltaX = event.clientX - mouseX;
    const deltaY = event.clientY - mouseY;

    targetRotationY += deltaX * 0.01;
    targetRotationX += deltaY * 0.01;
    targetRotationX = Math.max(-Math.PI / 2 + 0.1, Math.min(Math.PI / 2 - 0.1, targetRotationX));

    const radius = camera.position.distanceTo(lookAtTarget);
    camera.position.x = lookAtTarget.x + Math.cos(targetRotationY) * Math.cos(targetRotationX) * radius;
    camera.position.y = lookAtTarget.y + Math.sin(targetRotationX) * radius;
    camera.position.z = lookAtTarget.z + Math.sin(targetRotationY) * Math.cos(targetRotationX) * radius;
    camera.lookAt(lookAtTarget);

    mouseX = event.clientX;
    mouseY = event.clientY;
}

function onMouseWheel(event) {
    event.preventDefault();
    if (!camera || !lookAtTarget) return;

    const factor = event.deltaY > 0 ? 1.1 : 0.9;
    camera.position.sub(lookAtTarget).multiplyScalar(factor).add(lookAtTarget);
}

// Animasyon dongusu
function animate() {
    requestAnimationFrame(animate);
    if (renderer && scene && camera) {
        renderer.render(scene, camera);
    }
}
