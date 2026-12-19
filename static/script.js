const memberContainer = document.getElementById("memberContainer");
const availableCount = document.getElementById("availableCount");
const totalCount = document.getElementById("totalCount");
const message = document.getElementById("message");


// Load team members from Flask API
async function loadMembers() {

    try {

        const response = await fetch("/members");

        if (!response.ok) {
            throw new Error("Failed to load members");
        }

        const data = await response.json();

        memberContainer.innerHTML = "";

        availableCount.textContent = data.available_count;
        totalCount.textContent = data.members.length;

        data.members.forEach(member => {

            const card = document.createElement("div");

            card.className = member.available
                ? "member-card available"
                : "member-card unavailable";

            card.innerHTML = `
                <h3>${member.name}</h3>
                <p>${member.role}</p>

                <div class="toggle-container">

                    <span class="status">
                        ${member.available
                            ? "Available"
                            : "Not Available"}
                    </span>

                    <label class="toggle">

                        <input
                            type="checkbox"
                            ${member.available ? "checked" : ""}
                            onchange="updateAvailability(
                                ${member.id},
                                this
                            )"
                        >

                        <span class="slider"></span>

                    </label>

                </div>
            `;

            memberContainer.appendChild(card);

        });

    } catch (error) {

        memberContainer.innerHTML =
            "<p>Unable to load team members. Please refresh.</p>";

    }

}


// Update availability in database
async function updateAvailability(memberId, toggle) {

    const previousValue = !toggle.checked;

    toggle.disabled = true;
    message.textContent = "Updating availability...";

    try {

        const response = await fetch(`/members/${memberId}`, {

            method: "PATCH",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                available: toggle.checked
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Update failed");
        }

        const member = data.member;

        const card = toggle.closest(".member-card");

        card.className = member.available
            ? "member-card available"
            : "member-card unavailable";

        card.querySelector(".status").textContent =
            member.available
                ? "Available"
                : "Not Available";

        availableCount.textContent = data.available_count;

        message.textContent = "Availability updated successfully!";

        message.style.color = "green";

    } catch (error) {

        toggle.checked = previousValue;

        message.textContent =
            "Update failed. Please try again.";

        message.style.color = "red";

    } finally {

        toggle.disabled = false;

    }

}


// Load members when page opens
loadMembers();
