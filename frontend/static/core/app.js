const menuButton = document.getElementById('menuButton');
const mainNav = document.getElementById('mainNav');
if (menuButton && mainNav) {
  menuButton.addEventListener('click', () => mainNav.classList.toggle('open'));
}

// Courses: the search box and the level buttons narrow the same list together.
const search = document.getElementById('courseSearch');
const levelButtons = document.querySelectorAll('.level-tabs [data-filter]');
let activeLevel = 'all';

function filterCourses() {
  const term = search ? search.value.trim().toLowerCase() : '';
  document.querySelectorAll('.course-card').forEach(card => {
    const matchesLevel = activeLevel === 'all' || card.dataset.level === activeLevel;
    const matchesTerm = card.textContent.toLowerCase().includes(term);
    card.style.display = matchesLevel && matchesTerm ? '' : 'none';
  });
}

if (search) {
  search.addEventListener('input', filterCourses);
}

levelButtons.forEach(button => {
  button.addEventListener('click', () => {
    levelButtons.forEach(item => item.classList.remove('active'));
    button.classList.add('active');
    activeLevel = button.dataset.filter;
    filterCourses();
  });
});

const challengeButtons = document.querySelectorAll('[data-challenge-filter]');
challengeButtons.forEach(button => {
  button.addEventListener('click', () => {
    challengeButtons.forEach(item => item.classList.remove('active'));
    button.classList.add('active');
    const language = button.dataset.challengeFilter;
    document.querySelectorAll('.challenge-card[data-challenge-language]').forEach(card => {
      card.style.display = language === 'all' || card.dataset.challengeLanguage === language ? '' : 'none';
    });
  });
});
