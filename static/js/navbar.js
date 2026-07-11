document.addEventListener("DOMContentLoaded", () => {

    console.log("Navbar loaded");

    const token = localStorage.getItem("token");

    const guestLinks = document.querySelectorAll(".guest-only");
    const userLinks = document.querySelectorAll(".user-only");
    const adminLinks = document.querySelectorAll(".admin-only");

    if (!token) {

        guestLinks.forEach(link => link.classList.remove("d-none"));
        userLinks.forEach(link => link.classList.add("d-none"));
        adminLinks.forEach(link => link.classList.add("d-none"));

    } else {

        guestLinks.forEach(link => link.classList.add("d-none"));
        userLinks.forEach(link => link.classList.remove("d-none"));

        fetch("/auth/me", {
            headers: {
                Authorization: `Bearer ${token}`
            }
        })
        .then(res => res.json())
        .then(user => {
            if (user.role === "admin") {
                adminLinks.forEach(link => link.classList.remove("d-none"));
            }
        });
    }

    const logoutBtn = document.getElementById("logoutBtn");

    if (logoutBtn) {
        logoutBtn.addEventListener("click", () => {
            localStorage.removeItem("token");
            window.location.href = "/";
        });
    }

});