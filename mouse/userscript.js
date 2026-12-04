// ==UserScript==
// @name         Speed Controls
// @match        https://allen-in.zoom.us/rec/play/*
// @match        https://narayanagroup.zoom.us/rec/play/*
// @connect localhost
// @connect 127.0.0.1
// @grant        GM_xmlhttpRequest
// ==/UserScript==


(function () {

    window.addEventListener("keydown", (e) => {

        if (e.key === "ArrowUp") {

            GM_xmlhttpRequest({
                method: "GET",
                url: "http://127.0.0.1:2610/speedup",

                onload: function(res) {
                    console.log("speedup success");
                },

                onerror: function(err) {
                    console.error(err);
                }
            });

        }

        else if (e.key === "ArrowDown") {

            GM_xmlhttpRequest({
                method: "GET",
                url: "http://127.0.0.1:2610/speeddown",

                onload: function(res) {
                    console.log("speeddown success");
                },

                onerror: function(err) {
                    console.error(err);
                }
            });

        }

    }, true);

})();
