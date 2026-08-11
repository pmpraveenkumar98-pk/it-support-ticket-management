const form = document.getElementById("ticketForm");
const message = document.getElementById("message");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const ticketData = {
        employee_name: document.getElementById("employee_name").value,
        employee_id: document.getElementById("employee_id").value,
        email: document.getElementById("email").value,
        phone: document.getElementById("phone").value,
        category: document.getElementById("category").value,
        department: document.getElementById("department").value,
        priority: document.getElementById("priority").value,
        title: document.getElementById("title").value,
        description: document.getElementById("description").value
    };

    try {

        const response = await fetch(
            "http://<BACKEND-IP>:31332/ticket",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(ticketData)
            }
        );

        const result = await response.json();

        if (response.ok) {
            message.textContent = result.message;
            form.reset();
        } else {
            message.textContent = result.error || "Failed to create ticket";
        }

    } catch (error) {

        message.textContent = "Connection Failed";
        console.error(error);

    }

});
