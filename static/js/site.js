const mobileToggle = document.querySelector("[data-mobile-toggle]");
const mobileMenu = document.querySelector("[data-mobile-menu]");

if (mobileToggle && mobileMenu) {
    mobileToggle.addEventListener("click", () => {
        mobileMenu.classList.toggle("hidden");
    });
}

const mainImage = document.querySelector("#main-product-image");
const galleryThumbs = document.querySelectorAll(".gallery-thumb");

if (mainImage && galleryThumbs.length) {
    galleryThumbs[0].classList.add("active");

    galleryThumbs.forEach((thumb) => {
        thumb.addEventListener("click", () => {
            mainImage.src = thumb.dataset.galleryImage;
            mainImage.alt = thumb.dataset.galleryAlt;
            galleryThumbs.forEach((item) => item.classList.remove("active"));
            thumb.classList.add("active");
        });
    });
}
