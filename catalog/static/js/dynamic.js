function setOnMaintenance (id)
{
    const xhttp = new XMLHttpRequest(); // Create a new XMLHttpRequest object
    xhttp.onload = function()
    {   
        // When the request is complete, this function is called
        // and the response is available in this.responseText
        obj = JSON.parse(this.responseText);
        document.getElementById("span-" + id).innerHTML = obj.new_button;// Update the button text
        document.getElementById("para-" + id).innerHTML = obj.new_status;// Update the status text
        document.getElementById("para-" + id).className = obj.new_style;// Update the status class
    };
    xhttp.open("GET", "/catalog/set_book_on_maintenance/" + id);
    xhttp.send();//parte la rhiesta
}

