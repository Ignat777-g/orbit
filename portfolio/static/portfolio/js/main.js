document.querySelectorAll('form[action*="delete"]').forEach((form) => {
  form.addEventListener('submit', (event) => {
    if (!window.confirm('Точно удалить?')) {
      event.preventDefault();
    }
  });
});
