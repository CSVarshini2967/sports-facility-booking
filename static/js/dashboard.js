const token = localStorage.getItem("token");

async function loadDashboard() {

    const response = await fetch("/auth/me", {

        headers: {
            Authorization: `Bearer ${token}`
        }

    });

    const user = await response.json();
    console.log("User:", user);
    console.log("Full Name:", user.full_name);
    document.getElementById("welcome").innerHTML =
        `Welcome Back, ${user.full_name} 👋`;

    document.getElementById("welcomeName").innerText =
        user.full_name;

    document.getElementById("email").innerText =
        user.email;

    document.getElementById("role").innerText =
        user.role;

    // Sports Count

    fetch("/sports")
        .then(res => res.json())
        .then(data => {

            document.getElementById("sportsCount").innerText =
                data.length;

        });

    // Facilities Count

    fetch("/facilities")
        .then(res => res.json())
        .then(data => {

            document.getElementById("facilityCount").innerText =
                data.length;

        });

    // Booking Count

    fetch("/bookings", {

        headers: {
            Authorization: `Bearer ${token}`
        }

    })
    .then(res => res.json())
    .then(data => {

        document.getElementById("bookingCount").innerText =
            data.length;

    });

}

loadDashboard();

function logout(){

    localStorage.removeItem("token");

    window.location.href="/";

}