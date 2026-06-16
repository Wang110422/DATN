import { useMemo, useState, useEffect } from "react";
import AppSidebar from "@/components/AppSidebar";
import { FrameLog, VideoLog, Violation } from "@/data/violations";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { ChevronDown, ChevronRight, Download, FileText, Video } from "lucide-react";
import { useToast } from "@/components/ui/use-toast";
import { violationsApi } from "@/api/violations.api";
import { useRoomsStore } from "@/data/roomsStore";
import { frameLogsApi } from "@/api/frame_logs.api";
import { VideoLogsApi } from "@/api/video_logs.api";
const fmt = (iso: string) => new Date(iso).toLocaleString("vi-VN");


const downloadBlob = (blob: Blob, filename: string) => {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
};

const downloadCsv = (header: string[], rows: string[][], filename: string) => {
  const escape = (t: string) => `"${String(t).replace(/"/g, '""')}"`;
  const csv =
    "\uFEFF" + [header.map(escape).join(","), ...rows.map((r) => r.map(escape).join(","))].join("\n");
  downloadBlob(new Blob([csv], { type: "text/csv;charset=utf-8;" }), filename);
};

const ReportsPage = () => {
  const [expanded, setExpanded] = useState<number | null>(null);
  const { toast } = useToast();
  const [violations, setViolations] = useState<Violation[]>([]);
  const rooms = useRoomsStore();

  const grouped = useMemo(

    () =>
      rooms.map((r) => ({
        room: r,
        list: violations.filter((v) => v.room.id === r.id),
      })),
    [rooms, violations],
  );
  useEffect(() => {
    const fetchData = async () => {
      const data = await violationsApi.list();
      const mapped: Violation[] = await Promise.all(
        data.map(async (v) => {
          const rawFrameLogs = await frameLogsApi.listByViolation(v.id);
          const rawVideoLogs = await VideoLogsApi.listByViolation(v.id);
          const frameLogs: FrameLog[] = rawFrameLogs.map((f: any) => ({
            id: f.id,
            violationId: v.id,
            frameId: f.frame_id,
            behavior: f.behavior,
            confidence: f.confidence
          }));
          console.log("frameLogs", frameLogs)
          const videoLogs: VideoLog[] = rawVideoLogs.map((vl: any) => ({
            id: vl.id,
            violationId: v.id,
            behavior: vl.behavior,
            startTime: vl.start_time,
            endTime: vl.end_time,
          }));
          console.log("videoLog", videoLogs)
          return {
            id: v.id,
            studentId: v.student_id,
            studentName: v.student_name,
            room_name: v.room.name,
            reason: v.reason,
            image: v.image,
            time: v.time,
            videoUrl: v.video_url,
            frameLogs,
            videoLogs,
            room: v.room,
          };
        })
      );
      setViolations(mapped);
    };
    fetchData();
  }, []);
  const exportRoom = (room_name: string) => {
    const items = violations.filter((v) => v.room?.name === room_name);
    if (!items.length) return;
    downloadCsv(
      ["Ngày giờ", "Tên", "Lớp", "ID", "Phòng thi", "Tầng", "Tòa nhà", "Lỗi"],
      items.map((v) => [
        (v.time),
        v.studentName,
        v.room_name ?? "",
        v.studentId,
        v.room?.name ?? "",
        v.room?.floor ?? "",
        v.room?.building ?? "",
        v.reason,
      ]),
      `Báo cáo - ${(room_name)}.csv`,
    );

    toast({ title: "Đã xuất báo cáo phòng", description: room_name });
  };

  const exportFrameLog = (vid: typeof violations[number]) => {
    console.log("hehe")
    const lines = [
      `# Nhật ký vi phạm`,
      `Sinh viên: ${vid.studentName} (${vid.studentId})`,
      `Lớp: ${vid.room_name} | Phòng: ${vid.room_name} | ${vid.room.building} - ${vid.room.floor}`,
      `Thời điểm: ${fmt(vid.time)}`,
      `Hành vi: ${vid.reason}`,
      `Thời gian: ${vid.time}s`,
      `VideoLogs: `,
      `\tHành vi\t\t\t Thời gian bắt đầu \tThời gian kết thức`,
      ...vid.videoLogs.map((vi) => `\t${vi.behavior}\t${vi.startTime}\t\t\t${vi.endTime}`),
      `FrameLogs:`,
      `\tFrame\tHành vi\t\t\tĐộ tin cậy`,
      ...vid.frameLogs.map((f) => `\t${f.frameId}\t${f.behavior}\t${(f.confidence * 100).toFixed(1)}%`),
    ].join("\n");
    downloadBlob(new Blob([lines], { type: "text/plain;charset=utf-8;" }), `File log của học sinh ${vid.studentId} - ${vid.room_name} - ${fmt(vid.time)}.txt`);
    toast({ title: "Đã xuất file log", description: vid.studentName });
  };

  const exportVideo = async (vid: typeof violations[number]) => {
    try {
      const res = await fetch(vid.videoUrl);
      const blob = await res.blob();
      // downloadBlob(blob, `video-${vid.studentId}-${vid.videoStart}s-${vid.videoEnd}s.mp4`);
      toast({
        title: "Đã xuất video",
        // description: `${vid.studentName} • ${vid.videoStart}s → ${vid.videoEnd}s`,
      });
    } catch {
      toast({ title: "Không thể xuất video", description: vid.studentName });
    }
  };

  return (
    <div className="flex h-screen overflow-hidden">
      <AppSidebar activeKey="reports" />
      <main className="flex-1 flex flex-col overflow-hidden">
        <header className="px-6 py-4 border-b border-border">
          <h1 className="text-xl font-bold text-foreground">Báo cáo vi phạm</h1>
          <p className="text-sm text-muted-foreground">Danh sách phòng thi và các vi phạm được ghi nhận</p>
        </header>
        <div className="flex-1 overflow-auto p-6 space-y-3">
          {grouped.map(({ room, list }) => {
            const hasViolations = list.length > 0;
            const isOpen = expanded === room.id;
            return (
              <Card key={room.id} className="overflow-hidden">
                <div className="p-4 flex flex-wrap items-center gap-4">
                  <span className={`w-3 h-3 rounded-full ${hasViolations ? "bg-destructive" : "bg-emerald-500"}`} />
                  <div className="min-w-[180px]">
                    <div className="font-semibold text-foreground">{room.room}</div>
                    <div className="text-xs text-muted-foreground">
                      Lớp {room.className} • {room.building} • {room.floor}
                    </div>
                  </div>
                  <Badge variant={hasViolations ? "destructive" : "default"}>
                    {hasViolations ? `${list.length} vi phạm` : "Không vi phạm"}
                  </Badge>
                  <div className="ml-auto flex items-center gap-2">
                    <Button variant="outline" size="sm" disabled={!hasViolations} onClick={() => exportRoom(room.room)}>
                      <Download className="w-4 h-4" /> Xuất phòng
                    </Button>
                    <Button variant="ghost" size="sm" onClick={() => setExpanded(isOpen ? null : room.id)}>
                      {isOpen ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
                      Xem chi tiết
                    </Button>
                  </div>
                </div>
                {isOpen && (
                  <div className="border-t border-border p-4 bg-muted/30">
                    {hasViolations ? (
                      <div className="space-y-3">
                        {list.map((v) => (
                          <div key={v.id} className="flex flex-wrap gap-4 p-3 rounded-lg bg-background border border-border">
                            <img src={v.image} alt={v.studentName} className="w-32 h-20 object-cover rounded-md" />
                            <div className="flex-1 min-w-[200px] text-sm">
                              <div className="font-semibold">
                                {v.studentName} <span className="text-muted-foreground font-normal">({v.studentId})</span>
                              </div>
                              <div className="text-muted-foreground">Lớp {v.room.class_name}</div>
                              <div className="mt-1 text-destructive">{v.reason}</div>
                              <div className="mt-1 text-xs text-muted-foreground">
                                Đoạn video: {fmt(v.time)}  {v.frameLogs.length} frame ghi nhận
                              </div>
                            </div>
                            <div className="flex flex-col gap-2 self-center">
                              {/* <Button size="sm" variant="outline" onClick={() => exportVideo(v)}>
                                <Video className="w-4 h-4" /> Xuất video
                              </Button> */}
                              <Button size="sm" variant="outline" onClick={() => exportFrameLog(v)}>
                                <FileText className="w-4 h-4" /> Xuất file log
                              </Button>
                            </div>
                          </div>
                        ))}
                      </div>
                    ) : (
                      <div className="text-sm text-muted-foreground italic">Không có vi phạm.</div>
                    )}
                  </div>
                )}
              </Card>
            );
          })}
        </div>
      </main>
    </div>
  );
};

export default ReportsPage;
