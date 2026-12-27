/* FRUTIX: экран во время установки — логотип и название */
import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation
{
    id: presentation

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#2E2A24"
        }
        Column {
            anchors.centerIn: parent
            spacing: 24
            Image {
                source: "slide-logo.png"
                width: 160; height: 160
                fillMode: Image.PreserveAspectFit
                smooth: true
                anchors.horizontalCenter: parent.horizontalCenter
            }
            Text {
                text: "Frutix"
                color: "#A8D84A"
                font.pixelSize: 44
                font.bold: true
                anchors.horizontalCenter: parent.horizontalCenter
            }
        }
    }

    function onActivate() { }
    function onLeave() { }
}
