console.log("AUTH JS LOADED");
const registerForm = document.getElementById("registerForm");

if (registerForm) {

    registerForm.addEventListener("submit", async function (e) {

        e.preventDefault();

        const user = {

            full_name: document.getElementById("full_name").value,

            email: document.getElementById("email").value,

            phone_number: document.getElementById("phone_number").value,

            password: document.getElementById("password").value,

            role: "customer"

        };

        const response = await fetch("/auth/register", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(user)

        });

        const data = await response.json();

        if (response.ok) {

            alert("Registration Successful!");

            window.location.href = "/login";

        } else {

            alert(data.detail);

        }

    });

}

const loginForm = document.getElementById("loginForm");

if (loginForm) {

    loginForm.addEventListener("submit", async function (e) {

        e.preventDefault();

        const credentials = {
            email: document.getElementById("email").value,
            password: document.getElementById("password").value
        };

        try {

            // Login
            const response = await fetch("/auth/login", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(credentials)
            });

            const data = await response.json();

            console.log("LOGIN RESPONSE:", data);

            if (!response.ok) {
                alert(data.detail);
                return;
            }

            // Save token
            localStorage.setItem("token", data.access_token);

            // Get logged in user
            const meResponse = await fetch("/auth/me", {
                headers: {
                    "Authorization": `Bearer ${data.access_token}`
                }
            });

            console.log("ME STATUS:", meResponse.status);

            const me = await meResponse.json();

            console.log("ME RESPONSE:", me);
            console.log("ME:", me);
            console.log("ROLE:", me.role);

            if (me.role === "admin") {

                window.location.href = "/admin/dashboard";

            } else {

                window.location.href = "/dashboard";

            }

        } catch (err) {

            console.error(err);
            alert("Login failed");

        }

    });

}