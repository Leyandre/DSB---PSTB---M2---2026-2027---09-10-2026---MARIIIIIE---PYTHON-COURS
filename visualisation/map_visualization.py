
import folium
from folium.plugins import MarkerCluster
from pathlib import Path


def create_velib_map():

    carte = folium.Map(
        location=[48.8566, 2.3522],
        zoom_start=13,
        tiles="OpenStreetMap",
        control_scale=True
    )

    # Création du MarkerCluster
    marker_cluster = MarkerCluster(
        name="Stations Vélib",
        options={
            "maxClusterRadius": 50,
            "disableClusteringAtZoom": 17,
            "showCoverageOnHover": False
        }
    ).add_to(carte)

    script = f"""
    <script>

    document.addEventListener("DOMContentLoaded", function() {{

        var map = {carte.get_name()};
        var cluster = {marker_cluster.get_name()};

        window.velibMap = map;
        window.stationMarkers = {{}};

        window.updateStations = function(stations) {{

            stations.forEach(function(s) {{

                var id = s["Identifiant station"];
                var taux = Number(s["Taux de velos disponibles"]);

                if (!Number.isFinite(taux) ||
                    !Number.isFinite(Number(s["Latitude"])) ||
                    !Number.isFinite(Number(s["Longitude"]))) return;

                taux = Math.max(0, Math.min(100, taux));

                var color = getColor(taux);

                var popup = `
                    <b>${{s["Nom station"]}}</b><br>
                    Vélos disponibles :
                    ${{s["Nombre total vélos disponibles"]}}<br>
                    Taux de disponibilité : ${{taux}} %
                `;

                if (window.stationMarkers[id]) {{

                    // Actualisation du marqueur existant
                    window.stationMarkers[id].setStyle({{
                        fillColor: color,
                        color: color
                    }});

                    window.stationMarkers[id].setPopupContent(popup);

                }} else {{

                    // Création d'un nouveau marqueur
                    var marker = L.circleMarker(
                        [
                            Number(s["Latitude"]),
                            Number(s["Longitude"])
                        ],
                        {{
                            radius: 7,
                            color: color,
                            fillColor: color,
                            fillOpacity: 0.85
                        }}
                    );

                    marker.bindPopup(popup);

                    // Ajout au cluster
                    cluster.addLayer(marker);

                    window.stationMarkers[id] = marker;
                }}

            }});
        }};

        function getColor(taux) {{

            if (taux < 25) return "red";
            if (taux < 50) return "orange";
            if (taux < 75) return "yellow";

            return "green";
        }}

        async function refreshStations() {{

            try {{

                const response = await fetch("/stations");
                const stations = await response.json();

                window.updateStations(stations);

            }} catch(error) {{

                console.error("Erreur actualisation :", error);

            }}
        }}

        refreshStations();

        setInterval(refreshStations, 5000);

    }});

    </script>
    """

    carte.get_root().html.add_child(
        folium.Element(script)
    )

    dossier = Path(__file__).parent / "templates"
    dossier.mkdir(exist_ok=True)

    carte.save(dossier / "velib_map.html")
