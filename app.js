// app.js - KESİN ÇÖZÜM
(function() {
  // DOM elementlerini al
  const countriesGrid = document.getElementById('countriesGrid');
  const citiesSection = document.getElementById('citiesSection');
  const citiesGrid = document.getElementById('citiesGrid');
  const cityDetail = document.getElementById('cityDetail');
  const cityTitle = document.getElementById('cityTitle');
  const cityImages = document.getElementById('cityImages');
  const cityDescription = document.getElementById('cityDescription');
  const backBtn = document.getElementById('backBtn');
  const toast = document.getElementById('toast');

  // Veri
  const data = window.TRAVEL_DATA || {};
  let currentCountry = null;

  // Toast göster
  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => {
      toast.classList.remove('show');
    }, 2000);
  }

  // Ülkeleri göster
  function renderCountries() {
    alert('renderCountries çalıştı'); // Telefonda görülsün diye
    const countries = window.COUNTRIES || [];
    if (!countriesGrid) {
      alert('countriesGrid bulunamadı!');
      return;
    }
    
    countriesGrid.innerHTML = '';
    alert(countries.length + ' ülke yüklenecek');
    
    countries.forEach((country, index) => {
      const card = document.createElement('div');
      card.className = 'country-card';
      card.dataset.country = country.id;
      
      card.innerHTML = `
        <img src="${country.thumb}" alt="${country.name}" class="country-image" loading="lazy">
        <div class="country-overlay">
          <div class="country-name">${country.name}</div>
          <div class="country-cities">${country.cities.length} cities</div>
        </div>
      `;
      
      card.onclick = function() {
        showCities(country.id);
      };
      
      countriesGrid.appendChild(card);
    });
    alert('Ülkeler eklendi: ' + countriesGrid.children.length);
  }

  // Şehirleri göster
  window.showCities = function(countryId) {
    alert('Şehirler gösteriliyor: ' + countryId);
    const countryData = data[countryId];
    if (!countryData) {
      showToast('Veri yükleniyor...');
      setTimeout(() => showCities(countryId), 1000);
      return;
    }
    
    currentCountry = countryId;
    citiesGrid.innerHTML = '';
    
    Object.keys(countryData).forEach(cityName => {
      const btn = document.createElement('button');
      btn.className = 'city-btn';
      btn.textContent = cityName;
      btn.onclick = function() {
        showCityDetail(countryId, cityName);
      };
      citiesGrid.appendChild(btn);
    });
    
    citiesSection.classList.remove('hidden');
    cityDetail.classList.add('hidden');
    citiesSection.scrollIntoView({ behavior: 'smooth' });
  };

  // Şehir detayı
  function showCityDetail(countryId, cityName) {
    alert('Detay gösteriliyor: ' + cityName);
    const cityData = data[countryId] && data[countryId][cityName];
    if (!cityData) {
      showToast('Bilgi bulunamadı');
      return;
    }
    
    cityTitle.textContent = cityName;
    
    cityImages.innerHTML = '';
    const images = cityData.images || [];
    images.forEach(imgSrc => {
      const img = document.createElement('img');
      img.src = imgSrc;
      img.alt = cityName;
      img.loading = 'lazy';
      cityImages.appendChild(img);
    });
    
    cityDescription.innerHTML = (cityData.description || '').replace(/\n/g, '<br>');
    
    cityDetail.classList.remove('hidden');
    cityDetail.scrollIntoView({ behavior: 'smooth' });
  }

  // Geri dön
  if (backBtn) {
    backBtn.onclick = function() {
      cityDetail.classList.add('hidden');
    };
  }

  // Sayfa yüklendiğinde çalıştır
  window.addEventListener('load', function() {
    alert('Sayfa yüklendi');
    renderCountries();
  });
})();
