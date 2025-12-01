var artist_one_img = document.getElementById("artist_one_img")
var artist_two_img = document.getElementById("artist_two_img")
var artist_one_name = document.getElementById("artist_one_name")
var artist_two_name = document.getElementById("artist_two_name")
var artist_one_genre = document.getElementById("artist_one_genre")
var artist_two_genre = document.getElementById("artist_two_genre")
var artist_one_popularity = document.getElementById("artist_one_popularity")
var artist_two_popularity = document.getElementById("artist_two_popularity")
var artist_one_followers = document.getElementById("artist_one_followers")
var artist_two_followers = document.getElementById("artist_two_followers")
var compare_btn = document.getElementById("compare")
var error_message = document.getElementById("error_message")
var a1_image;
var a2_image;


async function update() {
fetch("artists.json").then(req => req.json()).then(data => {
    let listOfArtists = []
 //   var listOfItems =  data.artists.items;
    var artist_one = document.getElementById("artist_one_text_field").value
    var artist_two = document.getElementById("artist_two_text_field").value

let a1Data = -1;
let a1Item = -1;
let a2Data = -1;
let a2Item = -1;

let a1Found = false;
let a2Found = false;

outer:
for (let i = 0; i < data.length; i++) {

    let items = data[i].artists.items;

    for (let j = 0; j < items.length; j++) {
        let name = items[j].name.trim().toLowerCase();

        if (a1Found == false && name === artist_one.trim().toLowerCase()) {
            a1Data = i;
            a1Item = j;
            a1Found = true;
        }

        if (a2Found == false && name === artist_two.trim().toLowerCase()) {
            a2Data = i;
            a2Item = j;
            a2Found = true;
        }

        if (a1Found == true && a2Found == true) {
            break outer;
        }
    }
}



   if (a1Found == true && a2Found == true) {

        let a1_items = data[a1Data].artists.items[a1Item]
        artist_one_img.src = a1_items.images[0].url
        artist_one_name.textContent = a1_items.name

        if (a1_items.genres.length == 0) {
            artist_one_genre.textContent = "Not Listed"
        } else {
            artist_one_genre.textContent = a1_items.genres[0]
        }

        artist_one_popularity.textContent = a1_items.popularity
        artist_one_followers.textContent = a1_items.followers.total

        let a2_items = data[a2Data].artists.items[a2Item]
        artist_two_img.src = a2_items.images[0].url
        artist_two_name.textContent = a2_items.name

        if (a2_items.genres.length == 0) {
            artist_two_genre.textContent = "Not Listed"
        } else {
            artist_two_genre.textContent = a2_items.genres[0]
        }

        artist_two_popularity.textContent = a2_items.popularity;
        artist_two_followers.textContent = a2_items.followers.total


        var artist_one_link = document.getElementById("artist_one_link");
        var artist_two_link = document.getElementById("artist_two_link");
        artist_one_link.href = a1_items.external_urls.spotify;
        artist_two_link.href = a1_items.external_urls.spotify;


   } else {
       error_message.textContent = "Invalid input"
    }
});
}

compare_btn.addEventListener("click",update)


