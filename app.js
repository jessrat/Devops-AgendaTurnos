(function () {
  'use strict';
  var form = document.getElementById('appointment-form');
  var message = document.getElementById('form-message');
  if (!form || !message) return;

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    if (!form.reportValidity()) return;
    message.textContent = 'Solicitud de demostración recibida. No se enviaron ni almacenaron datos.';
    form.reset();
  });
}());
