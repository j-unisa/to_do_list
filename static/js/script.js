/**
 * Sends a DELETE request to the server and updates the UI upon success.
 * @param {string} task_id - The ID of the task to delete.
 * @param {HTMLElement} btn - The button element that was clicked.
 */
function delete_task(task_id, btn) {
    // Send asynchronous delete request to the Flask backend
    fetch(`/delete_task/${task_id}`, {
        method: 'DELETE',
    })
    .then(response => {
        // Validation: Ensure the server processed the request successfully (Status 200)        
        if (response.ok) {
            // DOM Manipulation: Locate the parent list item (<li>) and remove it from the page            
            const list_item = btn.closest('li');
            list_item.remove();
            return response.json();
        } else {
            console.error('Failed to delete');
        }
    })
    .then(data => {
        if (data) console.log(data.message);
    })
    .catch(error => {
        // Network Error Handling
        console.error('Error:', error);
    });
}
