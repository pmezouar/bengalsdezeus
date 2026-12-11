document.addEventListener("DOMContentLoaded", () => {
  const is_kitten = document.querySelector("#isKitten");
  is_kitten.addEventListener("change", changeFormKitten);
});

function changeFormKitten() {
  const div_is_kitten = document.querySelector("#divKitten");
  const div_is_cat = document.querySelector("#divCat");

  if (this.checked) {
    div_is_cat.style.display = "none";
    div_is_kitten.style.display = "grid";
  } else {
    div_is_kitten.style.display = "none";
    div_is_cat.style.display = "grid";
  }
}

function confirmDelete() {
  const confirmDeleteCat = confirm("Souhaitez-vous supprimer ce chat ?");

  if (confirmDeleteCat) {
    const deleteForm = document.querySelector("#delete-form");
    deleteForm.submit();
    console.log("Suppression confirmée");
  } else {
    console.log("Suppression annulée");
  }
}
