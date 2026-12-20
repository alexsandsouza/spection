import type { Metadata } from "next";
import "./globals.css";
import PrivacyPanel from "./privacy-panel";
export const metadata: Metadata = {title:"SPECTION | Engenharia de Software Guiada por IA",description:"Construa software verificável com especificações e IA responsável."};
export default function Layout({children}:{children:React.ReactNode}) {return <html lang="pt-BR"><body>{children}<PrivacyPanel/></body></html>}
