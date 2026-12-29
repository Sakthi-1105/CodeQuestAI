const menuButton = document.getElementById('menuButton');
const mainNav = document.getElementById('mainNav');
if (menuButton && mainNav) {
  menuButton.addEventListener('click', () => mainNav.classList.toggle('open'));
}

const search = document.getElementById('courseSearch');
if (search) {
  search.addEventListener('input', () => {
    const term = search.value.toLowerCase();
    document.querySelectorAll('.course-card').forEach(card => {
      card.style.display = card.textContent.toLowerCase().includes(term) ? '' : 'none';
    });
  });
}

document.querySelectorAll('.level-tabs [data-filter]').forEach(button => {
  button.addEventListener('click', () => {
    document.querySelectorAll('.level-tabs [data-filter]').forEach(item => item.classList.remove('active'));
    button.classList.add('active');
    const filter = button.dataset.filter;
    document.querySelectorAll('.course-card').forEach(card => {
      card.style.display = filter === 'all' || card.dataset.level === filter ? '' : 'none';
    });
  });

  document.querySelectorAll('[data-challenge-filter]').forEach(button => {
    button.addEventListener('click', () => {
      document.querySelectorAll('[data-challenge-filter]').forEach(item => item.classList.remove('active'));
      button.classList.add('active');
      const language = button.dataset.challengeFilter;
      document.querySelectorAll('.challenge-card[data-challenge-language]').forEach(card => {
        card.style.display = language === 'all' || card.dataset.challengeLanguage === language ? '' : 'none';
      });
    });
  });
});
