document.addEventListener('DOMContentLoaded', () => {
  const loginForm = document.getElementById('loginForm');
  const signupForm = document.getElementById('signupForm');
  const showSignupBtn = document.getElementById('showSignup');
  const showLoginBtn = document.getElementById('showLogin');
  const authContainer = document.getElementById('authContainer');
  const signupContainer = document.getElementById('signupContainer');
  const predictionContainer = document.getElementById('predictionContainer');
  const logoutBtn = document.getElementById('logoutBtn');

  const imageInput = document.getElementById('imageInput');
  const fileName = document.getElementById('fileName');
  const imagePreview = document.getElementById('imagePreview');
  const predictBtn = document.getElementById('predictBtn');
  const errorMessage = document.getElementById('errorMessage');

  // Show signup form
  showSignupBtn.addEventListener('click', () => {
    authContainer.classList.add('hidden');
    signupContainer.classList.remove('hidden');
  });

  // Show login form
  showLoginBtn.addEventListener('click', () => {
    signupContainer.classList.add('hidden');
    authContainer.classList.remove('hidden');
  });

  // Login form submit
  loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    errorMessage.textContent = '';
    const username = document.getElementById('loginUsername').value.trim();
    const password = document.getElementById('loginPassword').value.trim();

    try {
      const res = await fetch('/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, password }),
      });
      const data = await res.json();
      if (res.ok) {
        alert("Login successful!");
        authContainer.classList.add('hidden');
        predictionContainer.classList.remove('hidden');
      } else {
        errorMessage.textContent = data.error || 'Login failed';
      }
    } catch (err) {
      errorMessage.textContent = 'Error connecting to server';
      console.error('Login error:', err);
    }
  });

  // Signup form submit
  signupForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    errorMessage.textContent = ''; // Clear previous error messages

    // Collect form data
    const username = document.getElementById('signupUsername').value.trim();
    const password = document.getElementById('signupPassword').value.trim();
    const date_of_birth = document.getElementById('signupDOB').value.trim();
    const full_name = document.getElementById('signupFullName').value.trim();
    const email = document.getElementById('signupEmail').value.trim();

    const countryCode = document.getElementById('countryCode').value.trim();
    const localPhone = document.getElementById('signupPhone').value.trim();
    const phone = countryCode + localPhone;

    const address = document.getElementById('signupAddress').value.trim();
    const city = document.getElementById('signupCity').value.trim();
    const state = document.getElementById('signupState').value.trim();
    const zip_code = document.getElementById('signupZip')?.value.trim() || ''; // Handle missing zip code field
    const country = document.getElementById('signupCountry').value.trim();

    try {
      const res = await fetch('/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username,
          password,
          date_of_birth,
          full_name,
          email,
          phone,
          address,
          city,
          state,
          zip_code,
          country,
        }),
      });

      const data = await res.json();

      if (res.ok) {
        // Registration successful
        alert("Registration successful! Please log in.");
        signupContainer.classList.add('hidden'); // Hide signup form
        authContainer.classList.remove('hidden'); // Show login form
      } else {
        // Handle server-side validation errors
        errorMessage.textContent = data.error || 'Signup failed. Please try again.';
      }
    } catch (err) {
      // Handle network or unexpected errors
      errorMessage.textContent = 'Error connecting to server. Please try again later.';
      console.error('Signup error:', err);
    }
  });

  // Logout
  if (logoutBtn) {
    logoutBtn.addEventListener('click', async () => {
      try {
        const res = await fetch('/logout', { method: 'POST' });
        if (res.ok) {
          predictionContainer.classList.add('hidden');
          authContainer.classList.remove('hidden');
          resetPredictionUI();
        }
      } catch (err) {
        errorMessage.textContent = 'Error connecting to server';
        console.error('Logout error:', err);
      }
    });
  }

  // Image input change
  imageInput?.addEventListener('change', () => {
    errorMessage.textContent = '';
    if (imageInput.files && imageInput.files[0]) {
      fileName.textContent = imageInput.files[0].name;
      const reader = new FileReader();
      reader.onload = (e) => {
        imagePreview.src = e.target.result;
        imagePreview.classList.remove('hidden');
      };
      reader.readAsDataURL(imageInput.files[0]);
      predictBtn.disabled = false;
    } else {
      fileName.textContent = 'No file chosen';
      imagePreview.classList.add('hidden');
      predictBtn.disabled = true;
    }
  });

  // Predict button
  predictBtn?.addEventListener('click', async () => {
    errorMessage.textContent = '';
    if (!imageInput.files || !imageInput.files[0]) {
      errorMessage.textContent = 'Please select an image file';
      return;
    }
    const formData = new FormData();
    formData.append('file', imageInput.files[0]);

    try {
      const res = await fetch('/predict', {
        method: 'POST',
        body: formData,
      });
      const data = await res.json();
      if (res.ok) {
        alert(`Prediction: ${data.prediction}\nConfidence: ${(data.confidence * 100).toFixed(2)}%`);
      } else {
        errorMessage.textContent = data.error || 'Prediction failed';
      }
    } catch (err) {
      errorMessage.textContent = 'Error connecting to server';
      console.error('Prediction error:', err);
    }
  });

  function resetPredictionUI() {
    fileName.textContent = 'No file chosen';
    imagePreview.classList.add('hidden');
    predictBtn.disabled = true;
    imageInput.value = '';
  }

  // Background slideshow
  const mainContainer = document.getElementById('mainContainer');
  if (mainContainer) {
    const backgrounds = [
      "url('https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1470&q=80')",
      "url('https://images.unsplash.com/photo-1469474968028-56623f02e42e?auto=format&fit=crop&w=1470&q=80')",
      "url('https://images.unsplash.com/photo-1501004318641-b39e6451bec6?auto=format&fit=crop&w=1470&q=80')",
    ];
    let bgIndex = 0;

    function changeBackground() {
      mainContainer.style.backgroundImage = backgrounds[bgIndex];
      bgIndex = (bgIndex + 1) % backgrounds.length;
    }

    changeBackground();
    setInterval(changeBackground, 8000);
  }
});