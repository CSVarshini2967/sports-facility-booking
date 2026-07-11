const token = localStorage.getItem("token");

Promise.all([

    fetch("/sports").then(res => res.json()),

    fetch("/facilities").then(res => res.json()),

    fetch("/bookings", {
        headers: {
            Authorization: `Bearer ${token}`
        }
    }).then(res => res.json()),

    fetch("/users", {
        headers: {
            Authorization: `Bearer ${token}`
        }
    }).then(res => res.json())

])

.then(([sports, facilities, bookings, users]) => {

    document.getElementById("sportsCount").innerText = sports.length;

    document.getElementById("facilitiesCount").innerText = facilities.length;

    document.getElementById("bookingsCount").innerText = bookings.length;

    document.getElementById("usersCount").innerText = users.length;

});