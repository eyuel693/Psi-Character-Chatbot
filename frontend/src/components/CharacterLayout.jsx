import PsiPanel from "./PsiPanel";
import EmotionPanel from "./EmotionPanel";
import BigFivePanel from "./BigFivePanel";
import "../styles/layout.css";

export default function CharacterLayout({ children }) {
    return (
        <div className="layout-container">
            <div className="left-panel">
                <PsiPanel />
            </div>

            <div className="center-panel">
                {children}
            </div>

            <div className="right-panel">
                <EmotionPanel />
                <BigFivePanel />
            </div>
        </div>
    );
}
